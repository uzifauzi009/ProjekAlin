"""Progres 4 ALIN Kelompok 9. Simpan bersama progres3_primagraphia.py."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from progres3_primagraphia import BANNER_ECERAN_1, analisis, rupiah


def grafik_batang(judul, label, nilai, satuan, tujuan):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
    fig, ax = plt.subplots(figsize=(7.4, 2.55), layout="constrained")
    batang = ax.bar(label, nilai, color=["#24577D", "#BA5C26", "#53626E"], width=0.58)
    ax.set_title(judul, loc="left", fontsize=14, fontweight="bold", pad=10)
    ax.set_ylabel(satuan)
    ax.set_ylim(0, max(nilai) * 1.24)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda nilai, _: f"{nilai:,.0f}".replace(",", ".")))
    ax.bar_label(batang, labels=[rupiah(n) for n in nilai], padding=4, fontsize=10)
    ax.grid(axis="y", color="#DFE6EB", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="both", length=0)
    fig.savefig(tujuan, dpi=220, facecolor="white")
    plt.close(fig)


def buat_visualisasi(tujuan):
    tujuan = Path(tujuan)
    tujuan.mkdir(parents=True, exist_ok=True)

    x_awal, x_baru, biaya_awal, biaya_baru, biaya_eceran = analisis()
    label = ["Model awal", "Paket A +10%", "Eceran katalog"]
    grafik_batang(
        "Nilai X-Banner per unit", label,
        [x_awal[2], x_baru[2], BANNER_ECERAN_1],
        "Rupiah per unit", tujuan / "grafik_1_x_banner.png",
    )
    grafik_batang(
        "Biaya pesanan baru", label, [biaya_awal, biaya_baru, biaya_eceran],
        "Rupiah per pesanan", tujuan / "grafik_2_biaya_pesanan.png",
    )
    return [
        tujuan / "grafik_1_x_banner.png",
        tujuan / "grafik_2_biaya_pesanan.png",
    ]


def main():
    parser = argparse.ArgumentParser(description="Buat dua grafik tarif PrimaGraphia.")
    parser.add_argument("--folder", type=Path, default=Path("grafik_primagraphia"))
    tujuan = parser.parse_args().folder
    grafik = buat_visualisasi(tujuan)

    print("\nPROGRES 4 | Dua grafik disimpan:")
    for path in grafik:
        print(path)


if __name__ == "__main__":
    main()
