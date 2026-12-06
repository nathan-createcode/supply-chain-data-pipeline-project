# ADR 0001: Desain Lapisan Bronze

## Status
Diterima

## Konteks
Project portofolio data engineering butuh fondasi ingestion yang bisa
diulang, dengan sumber data Olist (file CSV dari Kaggle).

## Keputusan
- Sumber: `kagglehub.dataset_download`, tanpa token (dataset publik).
- Semua kolom data asli dimuat sebagai teks di Bronze, untuk mencegah
  Pandas menebak tipe secara salah. Buktinya, kode pos berawalan nol
  (`09790`, `01151`) tetap utuh. Kolom `_ingested_at` sengaja bertipe
  `timestamp with time zone`.
- Strategi load: full refresh (`replace` pada potongan pertama,
  `append` pada potongan berikutnya), bukan append murni, supaya
  skrip aman dijalankan berulang. Terbukti: run ulang membuat jumlah
  baris `orders` tetap 99441.
- Pembacaan file dipecah per potongan (chunk) 50.000 baris
  (`CHUNK_SIZE = 50000`), untuk membatasi pemakaian memori dan
  sebagai latihan pola yang dipakai pada data besar.
- Kegagalan bersifat fail-fast: satu tabel gagal menghentikan seluruh
  pipeline (`sys.exit(1)`), bukan melanjutkan dengan data yang mungkin
  tidak lengkap.

## Alternatif yang dipertimbangkan
- Membaca seluruh file sekaligus tanpa chunk: lebih sederhana, ditolak
  karena tidak melatih pola data besar yang akan dipakai di tahap
  PySpark.
- Menebak tipe data otomatis saat load: ditolak karena terbukti
  merusak data (lihat temuan kode pos di langkah 8.2.2).

## Konsekuensi
- Waktu eksekusi penuh pipeline: sekitar 90,5 detik (1 menit 30 detik)
  untuk `python -m src.main` di komputer lokal saya, satu kali
  pengukuran dengan `Measure-Command`. Angka ini mencakup pemuatan
  ulang kesembilan tabel (full refresh).
- Tantangan nyata:
  - Menjalankan file yang mengimpor dari `src` dengan
    `python scripts/reconcile.py` (atau tombol Run di VS Code) gagal
    dengan `ModuleNotFoundError: No module named 'src'`. Solusinya
    menjalankan dari folder utama sebagai modul:
    `python -m scripts.reconcile`, dan `python -m pytest` untuk tes.
  - Uji kegagalan dengan password salah di langkah 8.3 tidak bisa
    memicu error: pipeline tetap sukses. Penyebabnya terbukti di
    `pg_hba_file_rules`: aturan pertama untuk localhost bernilai
    `trust`, jadi server tidak menanyakan password. Sebagai gantinya
    saya menguji kegagalan dengan port yang salah (5999), yang
    berhenti dengan `Connection refused` dan tercatat di log.
  - Tes `load_settings` yang memeriksa variabel hilang gagal dengan
    `DID NOT RAISE` saat dijalankan setelah tes lain, tetapi lulus
    kalau dijalankan sendirian. Dugaan saya, `load_dotenv` di tes
    sebelumnya meninggalkan `DB_PASSWORD` di environment (belum saya
    periksa langsung). Setelah `monkeypatch.delenv` ditambahkan,
    semua tes lulus berurutan.