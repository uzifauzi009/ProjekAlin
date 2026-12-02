from pathlib import Path
from model_spl import hitung_spl


def olah_dataset():
    data = hitung_spl()
    return {
        "jumlah_produk": 3,
        "kuantitas_pesanan": [1, 500, 2],
        "biaya_model": data["biaya_awal"],
        "biaya_eceran": data["biaya_eceran"],
        "solusi": data["x_awal"],
    }


def buat_visualisasi(folder=None):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    data = hitung_spl()
    folder = Path(folder) if folder else Path("python/grafik_primagraphia")
    folder.mkdir(parents=True, exist_ok=True)

    labels = ["Model Awal", "Skenario +10%", "Eceran Katalog"]

    # 1. Grafik X-Banner
    plt.figure(figsize=(10, 5))
    vals_x = [data["x_awal"][2], data["x_baru"][2], data["banner_eceran"]]
    plt.bar(labels, vals_x, color=['blue', 'orange', 'green'])
    plt.title("Harga Satuan X-Banner (Hasil SPL vs Katalog)")
    plt.ylabel("Rupiah")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig(folder / "grafik_1_x_banner.png")
    plt.close()

    # 2. Grafik Biaya Total
    plt.figure(figsize=(10, 5))
    vals_total = [data["biaya_awal"], data["biaya_baru"], data["biaya_eceran"]]
    plt.bar(labels, vals_total, color=['blue', 'orange', 'red'])
    plt.title("Total Biaya Pesanan (UKM Package A)")
    plt.ylabel("Total Rupiah")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig(folder / "grafik_2_biaya_pesanan.png")
    plt.close()
    return [
        folder / "grafik_1_x_banner.png",
        folder / "grafik_2_biaya_pesanan.png",
    ]

if __name__ == "__main__":
    buat_visualisasi()
    print("Visualisasi berhasil dibuat di folder python/grafik_primagraphia")
