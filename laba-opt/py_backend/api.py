import io
import tempfile
import zipfile
from functools import lru_cache
from pathlib import Path

import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, ConfigDict, Field

from model_spl import hitung_spl
from progres3_primagraphia import analisis


app = FastAPI(
    title="PrimaGraphia Profit API",
    description="API simulasi laba yang mengintegrasikan model SPL dan data PrimaGraphia.",
    version="1.0.0",
)


class SimulationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    sim_count: int = Field(default=1000, ge=100, le=10_000)
    multiplier: float = Field(default=1.1, ge=0.8, le=1.5, allow_inf_nan=False)
    std_dev: float = Field(default=0.05, ge=0.0, le=0.1, allow_inf_nan=False)
    seed: int | None = Field(default=None, ge=0, le=4_294_967_295)


@lru_cache(maxsize=1)
def load_model_data():
    base_data = hitung_spl()
    x_awal, x_baru, biaya_awal, biaya_baru, biaya_eceran = analisis()

    from olah_data import olah_dataset

    processed_data = olah_dataset()
    np.testing.assert_allclose(base_data["x_awal"], x_awal, rtol=0, atol=1e-8)
    np.testing.assert_allclose(base_data["x_baru"], x_baru, rtol=0, atol=1e-8)
    np.testing.assert_allclose(
        [base_data["biaya_awal"], base_data["biaya_baru"], base_data["biaya_eceran"]],
        [biaya_awal, biaya_baru, biaya_eceran],
        rtol=0,
        atol=1e-8,
    )
    np.testing.assert_allclose(processed_data["solusi"], base_data["x_awal"], rtol=0, atol=1e-8)

    return {
        "base_data": base_data,
        "progres3": {
            "solusi_awal": x_awal.tolist(),
            "solusi_skenario": x_baru.tolist(),
            "biaya_awal": float(biaya_awal),
            "biaya_skenario": float(biaya_baru),
            "biaya_eceran": float(biaya_eceran),
        },
        "data_processing": processed_data,
    }


def _positive_normal(rng, mean, std_dev, size):
    samples = rng.normal(mean, std_dev, size)
    invalid = samples <= 0
    while np.any(invalid):
        samples[invalid] = rng.normal(mean, std_dev, int(np.count_nonzero(invalid)))
        invalid = samples <= 0
    return samples


@app.get("/health")
@app.get("/api/health")
@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "primagraphia-python"}


@app.post("/api/simulasi")
def simulate(request: SimulationRequest):
    model_data = load_model_data()
    rng = np.random.default_rng(request.seed)
    price_factors = _positive_normal(rng, request.multiplier, request.std_dev, request.sim_count)
    operating_factors = _positive_normal(rng, 0.15, 0.02, request.sim_count)

    prices = 465_000 * price_factors
    costs = model_data["base_data"]["biaya_awal"] * (price_factors * 0.85 + operating_factors)
    profits = prices - costs
    if not np.all(np.isfinite(profits)):
        raise HTTPException(status_code=500, detail="Hasil simulasi mengandung nilai non-finite.")

    optimal_index = int(np.argmax(profits))
    histogram, edges = np.histogram(profits, bins=14)
    if int(np.sum(histogram)) != request.sim_count:
        raise HTTPException(status_code=500, detail="Validasi jumlah sampel histogram gagal.")

    return {
        **model_data,
        "monte_carlo_summary": {
            "mean_profit": float(np.mean(profits)),
            "median_profit": float(np.median(profits)),
            "max_profit": float(profits[optimal_index]),
            "min_profit": float(np.min(profits)),
            "optimal_price": float(prices[optimal_index]),
            "optimal_cost": float(costs[optimal_index]),
            "profit_probability": float(np.mean(profits > 0) * 100),
        },
        "profit_distribution": {
            "counts": histogram.astype(int).tolist(),
            "edges": edges.astype(float).tolist(),
        },
        "workflow": [
            {"module": "model_spl", "status": "complete"},
            {"module": "progres3_primagraphia", "status": "complete"},
            {"module": "olah_data", "status": "complete"},
            {"module": "progres4_primagraphia", "status": "available"},
            {"module": "monte_carlo", "status": "complete"},
        ],
        "generated_charts": 0,
        "simulation_count": request.sim_count,
        "price_multiplier": request.multiplier,
        "std_dev": request.std_dev,
        "seed": request.seed,
    }


@app.post("/api/visualisasi")
def generate_visualizations():
    from olah_data import buat_visualisasi as buat_grafik_olah_data
    from progres4_primagraphia import buat_visualisasi as buat_grafik_progres4

    with tempfile.TemporaryDirectory(prefix="primagraphia-charts-") as temp_dir:
        temp_path = Path(temp_dir)
        progres4_dir = temp_path / "progres4"
        olah_data_dir = temp_path / "olah-data"
        progres4_charts = buat_grafik_progres4(progres4_dir)
        olah_data_charts = buat_grafik_olah_data(olah_data_dir)

        archive = io.BytesIO()
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zip_file:
            for chart in progres4_charts:
                zip_file.write(chart, arcname=f"progres4/{chart.name}")
            for chart in olah_data_charts:
                zip_file.write(chart, arcname=f"olah-data/{chart.name}")

    return Response(
        content=archive.getvalue(),
        media_type="application/zip",
        headers={"Content-Disposition": 'attachment; filename="primagraphia-visualisasi.zip"'},
    )
