"""Progres 3 ALIN Kelompok 9. Jalankan dengan Python 3 dan NumPy."""

import numpy as np


# Data acuan Progres 2, katalog PrimaGraphia diakses 9 November 2026.
# P: /products/digital_printing/print_b2. F: /product?p=140.
# K: /product?p=138. S: /products/sticker/sticker_vinyl_a3.
# A: /product?p=235. X1 dan X2: /product?p=20.
PAKET, POSTER, BROSUR_500 = 465_000, 38_700, 310_000
KARTU_NAMA, STIKER_3 = 24_200, 61_875
BANNER_ECERAN_1, BANNER_ECERAN_2 = 61_500, 123_000
ACUAN = np.array([PAKET, POSTER, BROSUR_500, KARTU_NAMA, STIKER_3,
                  BANNER_ECERAN_1, BANNER_ECERAN_2])
A = np.array([[1, 0, 0], [0, 500, 0], [1, 500, 1]])
Q = np.array([1, 500, 2])


# Tahap 1. Dua OBE dan substitusi balik mengikuti hitungan Progres 2.
b = np.array([POSTER, BROSUR_500, PAKET - KARTU_NAMA - STIKER_3])
aug = np.column_stack((A, b))
aug[2] -= aug[0]
aug[2] -= aug[1]
x3 = aug[2, 3] / aug[2, 2]
x2 = aug[1, 3] / aug[1, 1]
x1 = aug[0, 3] / aug[0, 0]
x_awal = np.array([x1, x2, x3])
biaya_awal = Q @ x_awal


# Tahap 2. Skenario, pemeriksaan masukan, dan pembandingan hasil.
def validasi_masukan(matriks, konstanta, jumlah, tarif):
    if matriks.shape != (3, 3) or konstanta.shape != (3,) or jumlah.shape != (3,):
        raise ValueError("Dimensi A, b, dan q harus 3×3, (3,), dan (3,).")
    if any(not np.all(np.isfinite(data)) or np.any(data < 0)
           for data in (matriks, konstanta, jumlah, tarif)):
        raise ValueError("Koefisien, jumlah, dan harga harus berhingga dan nonnegatif.")


def rupiah(nilai):
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def analisis():
    validasi_masukan(A, b, Q, ACUAN)
    harga_skenario = PAKET * 110 // 100
    b_baru = b.copy()
    b_baru[2] = harga_skenario - KARTU_NAMA - STIKER_3

    # Terapkan OBE Progres 2 yang sama pada vektor konstanta baru.
    aug_baru = np.column_stack((A, b_baru))
    aug_baru[2] -= aug_baru[0]
    aug_baru[2] -= aug_baru[1]
    x_baru = aug_baru[:, 3] / np.diag(aug_baru[:, :3])
    biaya_baru = Q @ x_baru
    biaya_eceran = POSTER + BROSUR_500 + BANNER_ECERAN_2

    for vektor, solusi, manual in (
        (b, x_awal, [38_700, 620, 30_225]),
        (b_baru, x_baru, [38_700, 620, 76_725]),
    ):
        np.testing.assert_allclose(A @ solusi, vektor, rtol=0, atol=1e-8)
        np.testing.assert_allclose(np.linalg.solve(A, vektor), solusi, rtol=0, atol=1e-8)
        np.testing.assert_allclose(solusi, manual, rtol=0, atol=1e-8)

    np.testing.assert_allclose(
        [biaya_awal, biaya_baru, biaya_eceran], [409_150, 502_150, 471_700],
        rtol=0, atol=1e-8,
    )
    np.testing.assert_allclose(x_baru - x_awal, [0, 0, harga_skenario - PAKET])
    if BANNER_ECERAN_2 != 2 * BANNER_ECERAN_1:
        raise AssertionError("Total eceran dua X-Banner berbeda dari 2 × tarif satu unit.")

    # Data sengaja dibuat salah untuk memeriksa penolakan masukan.
    for jumlah_uji, pesan in (([-1, 500, 2], "Input negatif ditolak"),
                             ([1, 500], "Dimensi salah ditolak")):
        try:
            validasi_masukan(A, b, np.array(jumlah_uji), ACUAN)
        except ValueError:
            print(pesan)
        else:
            raise AssertionError("Input uji yang tidak valid lolos pemeriksaan.")

    print("TAHAP 1 | ELIMINASI GAUSS")
    print("Matriks [A | b] setelah eliminasi:")
    print(aug)
    print("x awal (Rp):", *(rupiah(nilai) for nilai in x_awal))
    print("Biaya model awal:", rupiah(biaya_awal))
    print("\nTAHAP 2 | PAKET UKM A NAIK 10%")
    print("Harga paket baru:", rupiah(harga_skenario))
    print("x skenario (Rp):", *(rupiah(nilai) for nilai in x_baru))
    print("Biaya model skenario:", rupiah(biaya_baru))
    print("Biaya eceran:", rupiah(biaya_eceran))
    print("Kenaikan biaya model:", rupiah(biaya_baru - biaya_awal))
    print("LULUS | Substitusi, solver NumPy, dan hasil manual Progres 2 cocok.")
    return x_awal, x_baru, biaya_awal, biaya_baru, biaya_eceran


if __name__ == "__main__":
    analisis()
