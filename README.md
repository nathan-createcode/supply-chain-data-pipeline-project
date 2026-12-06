# supply-chain-pipeline

Project portofolio Data Engineer #1: pipeline data end-to-end dengan dataset
Olist Brazilian E-Commerce. Tahap 1 (Bronze layer) sudah selesai.

## Bronze Layer (Stage 1)

Mengunduh dataset Olist Brazilian E-Commerce dari Kaggle dan memuatnya
apa adanya (sebagai teks) ke schema `bronze` di PostgreSQL, sebagai
fondasi pipeline Silver/Gold di tahap berikutnya.

### Arsitektur

```
Kaggle (olistbr/brazilian-ecommerce)
   ↓ kagglehub
data/raw/*.csv (9 file)
   ↓ pandas (baca per potongan 50.000 baris, semua kolom sebagai teks)
   ↓ + kolom metadata (_source_file, _ingested_at)
PostgreSQL: schema bronze (9 tabel, full refresh)
```

### Prasyarat

- Python 3.12
- PostgreSQL 18.4
- Dataset publik, tidak butuh token Kaggle

### Cara menjalankan

1. Siapkan database (sekali saja). Buka `sql/00_setup.sql`, ganti
   `<PASSWORD>` dengan password pilihanmu, lalu jalankan dengan akun
   superuser PostgreSQL:
   - Baris 1 dan 2 membuat role `data_engineer` dan database
     `supply_chain_data_pipeline`.
   - Pindah koneksi ke database `supply_chain_data_pipeline`, lalu
     jalankan baris 3 untuk membuat schema `bronze`.
2. Buat virtual environment dan aktifkan (PowerShell):
   `python -m venv .venv` lalu `.venv\Scripts\Activate.ps1`
3. Pasang dependensi: `pip install -r requirements.txt`
4. Salin `.env.example` menjadi `.env`, lalu isi `DB_HOST`, `DB_PORT`,
   `DB_NAME`, `DB_USER`, dan `DB_PASSWORD`. Password harus sama dengan
   yang kamu pakai di langkah 1.
5. Jalankan pipeline dari folder utama: `python -m src.main`

### Hasil

Sembilan tabel di schema `bronze`. Jumlah baris tiap tabel sama dengan
file CSV-nya (direkonsiliasi dengan `python -m scripts.reconcile`).

| Tabel                             | Jumlah baris |
| --------------------------------- | ------------ |
| olist_customers_dataset           | 99.441       |
| olist_geolocation_dataset         | 1.000.163    |
| olist_order_items_dataset         | 112.650      |
| olist_order_payments_dataset      | 103.886      |
| olist_order_reviews_dataset       | 99.224       |
| olist_orders_dataset              | 99.441       |
| olist_products_dataset            | 32.951       |
| olist_sellers_dataset             | 3.095        |
| product_category_name_translation | 71           |

Setiap tabel punya dua kolom tambahan: `_source_file` (nama file asal) dan
`_ingested_at` (waktu muat, UTC).

### Tes

Jalankan dari folder utama: `python -m pytest -v`

Tes unit mencakup pembuatan nama tabel, penambahan kolom metadata,
pemuatan konfigurasi, dan validasi file hasil unduhan.

### Verifikasi

Lihat `docs/verification-log.md` untuk hasil rekonsiliasi baris,
pemeriksaan tipe data, uji idempotensi, dan uji kegagalan.

### Struktur folder

| Folder     | Isi                                                                      |
| ---------- | ------------------------------------------------------------------------ |
| `src/`     | Kode pipeline (config, logger, reader, download, database, loader, main) |
| `scripts/` | Skrip bantu, misalnya `reconcile.py`                                     |
| `tests/`   | Tes otomatis dengan pytest                                               |
| `docs/`    | Dokumentasi dan log verifikasi                                           |
| `sql/`     | Skrip SQL penyiapan database (00_setup.sql)                              |
