import numpy as np

def hitung_spl():
    """Logic inti SPL dari Progres 3"""
    # Data Acuan PrimaGraphia
    PAKET, POSTER, BROSUR_500 = 465000, 38700, 310000
    KARTU_NAMA, STIKER_3 = 24200, 61875
    BANNER_ECERAN_1 = 61500
    
    A = np.array([[1, 0, 0], [0, 500, 0], [1, 500, 1]])
    Q = np.array([1, 500, 2])
    b = np.array([POSTER, BROSUR_500, PAKET - KARTU_NAMA - STIKER_3])

    # Solver Awal
    x_awal = np.linalg.solve(A, b)
    biaya_awal = Q @ x_awal

    # Skenario Kenaikan 10%
    harga_skenario = PAKET * 110 // 100
    b_baru = b.copy()
    b_baru[2] = harga_skenario - KARTU_NAMA - STIKER_3
    
    x_baru = np.linalg.solve(A, b_baru)
    biaya_baru = Q @ x_baru
    biaya_eceran = POSTER + BROSUR_500 + (2 * BANNER_ECERAN_1)

    return {
        "x_awal": x_awal.tolist(),
        "x_baru": x_baru.tolist(),
        "biaya_awal": float(biaya_awal),
        "biaya_baru": float(biaya_baru),
        "biaya_eceran": float(biaya_eceran),
        "banner_eceran": float(BANNER_ECERAN_1)
    }

def get_system():
    """Interface untuk Script Induk / Monte Carlo"""
    data = hitung_spl()
    return {
        "A": [[1, 0, 0], [0, 500, 0], [1, 500, 1]],
        "b": [38700, 310000, 378925],
        "solution": data["x_awal"],
        "price_base": 465000
    }

if __name__ == "__main__":
    res = hitung_spl()
    print(f"Model Awal: {res['biaya_awal']}")
    print(f"Skenario: {res['biaya_baru']}")
