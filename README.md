# PrimaGraphia Profit Intelligence (`ProjekAlin`)

Repositori proyek **Aljabar Linear** yang mengintegrasikan pemodelan **Sistem Persamaan Linear (SPL)** menggunakan **Eliminasi Gauss** dengan **Simulasi Monte Carlo** untuk analisis biaya dan optimasi laba paket percetakan **PrimaGraphia** (*Paket UKM A*).

Aplikasi web ini dibangun dengan arsitektur *full-stack* (**Next.js 14** + **FastAPI Python Serverless**) dan di-*deploy* secara terpadu di **Vercel**.

---

## Struktur Repositori

```text
ProjekAlin/
├── Data/                              # Dataset katalog PrimaGraphia & hasil olah SPL (CSV & JSON)
├── image/                             # Aset gambar & dokumentasi visual proyek
└── laba-opt/                          # Aplikasi Web Full-Stack (Next.js + Python Serverless)
    ├── api/
    │   └── index.py                   # Entrypoint Python Serverless Function di Vercel
    ├── py_backend/
    │   ├── api.py                     # Endpoint FastAPI (/api/health, /api/simulasi, /api/visualisasi)
    │   ├── model_spl.py             # Perhitungan matriks koefisien & solusi SPL dasar
    │   ├── olah_data.py             # Pengolahan dataset & grafik perbandingan biaya
    │   ├── progres3_primagraphia.py # Eliminasi Gauss (OBE), substitusi balik & validasi skenario
    │   └── progres4_primagraphia.py # Generator visualisasi grafik tarif & biaya (Matplotlib)
    ├── src/                           # Antarmuka dashboard interaktif (Next.js App Router, Tailwind, GSAP)
    ├── requirements.txt               # Dependensi Python untuk Vercel Serverless
    └── vercel.json                    # Konfigurasi rewrite /api/* ke Python Serverless
