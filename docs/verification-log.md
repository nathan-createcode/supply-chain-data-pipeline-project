## 8.1 Rekonsiliasi jumlah baris

- Saya menulis `scripts/reconcile.py` sendiri: `count_file_rows`, `count_table_rows`, dan `main`.
- Perbaikan yang saya buat: `len(potongan)` (bukan `potongan`), `return` di luar loop, nama tabel lewat f-string `{nama_tabel}`, dan judul kolom lewat `print` teks biasa.
- `python scripts/reconcile.py` gagal dengan `ModuleNotFoundError: No module named 'src'`. Yang berhasil: **`python -m scripts.reconcile`**, dari folder utama.
- Hasil: **kesembilan tabel COCOK** (file CSV sama dengan `COUNT(*)` di tabel Bronze), termasuk `order_reviews` 99224.


## 8.2 Pemeriksaan isi data (di ekstensi PostgreSQL)

| Langkah | Hasil |
|---|---|
| 8.2.1 Tipe kolom | 5 kolom data asli `text`. `_source_file` `text`. `_ingested_at` `timestamp with time zone` (sengaja) |
| 8.2.2 Kode pos | Nol di depan utuh (`09790`, `01151`, ...) |
| 8.2.3 Tanggal kirim kosong | 2965 order, tersimpan sebagai NULL |
| 8.2.4 `_source_file` | Satu nilai: `olist_orders_dataset.csv` |

## 8.3 Idempotensi dan kegagalan

**Idempotensi (lulus):** `python -m src.main` dijalankan ulang. Jumlah baris orders tetap 99441, sementara `MAX(_ingested_at)` berubah dari 2026-10-18 menjadi 2026-11-17. Artinya tabel dimuat ulang (`replace`) tanpa baris dobel.

**Uji kegagalan:**
- **Password salah:** pipeline tetap sukses semua, padahal `.env` terbukti tersimpan. **bukti:** pg_hba_file_rules, baris 127.0.0.1 dan ::1 bernilai trust, baris scram-sha-256 ada di bawahnya. **alasan:** PostgreSQL memakai aturan pertama yang cocok, jadi password tidak pernah ditanyakan. **Query untuk mengecek:** "SELECT type, address, auth_method FROM pg_hba_file_rules;". **Satu kalimat peringatan:** trust aman untuk mesin belajar lokal, tidak untuk server sungguhan
- **Port salah (5999):** berhasil. Program berhenti sendiri dengan baris `ERROR ... Connection refused`, tercatat di terminal dan di `logs/pipeline.log`. Tidak ada log "selesai" yang berpura-pura sukses, dan `engine ditutup` tetap muncul, port tetap gagal karena servernya tidak ditemukan.
- **Dikembalikan ke normal:** run terakhir 9 file "sukses" dan baris DB_PASSWORD sudah dicek dengan mata dan benar.

## Hal-hal yang ditemukan di sepanjang jalan

- **Tutorial kurang tepat** di tiga tempat: perintah `python scripts/reconcile.py`, kalimat "semua `text`" di 8.2.1, dan uji password salah (tidak bisa memicu kegagalan di komputer saya) karena PostgreSQL lokal memakai trust untuk localhost.
- **`logs/*.log` tidak tampil di Explorer**, tapi filenya ada dan berfungsi. Penyebabnya pola `**/*.log` di **Files: Exclude** (bukan `.gitignore`). Baca lognya lewat terminal: `Get-Content logs\pipeline.log -Tail 10`. Menghapus pola itu opsional.
- Ada file lama `logs/log.pipeline.log` (nama terbalik, sisa September). Tidak mengganggu.
- nama_table diganti menjadi nama_tabel, lalu python -m scripts.reconcile dijalankan ulang dan kesembilan tabel tetap COCOK. Buktinya ada di terminalmu tadi.

## Status pengujian jalur gagal

Setelah Bagian 9, dua dari empat jalur gagal yang sebelumnya belum diuji sudah punya tes otomatis.

- `ValueError` di `config.py`: sudah diuji di `tests/test_config.py`. Tesnya menulis file `.env` sementara tanpa `DB_PASSWORD`, lalu memastikan `load_settings` melempar `ValueError`. Saat dijalankan setelah tes pertama, tes ini awalnya gagal dengan `DID NOT RAISE`, tetapi lulus kalau dijalankan sendirian. Kemungkinan besar `load_dotenv` dari tes pertama meninggalkan nilai di environment, dan penyebab itu belum saya periksa langsung. Setelah `monkeypatch.delenv("DB_PASSWORD", raising=False)` ditambahkan, keenam tes lulus berurutan.
- `MissingFilesError`: sudah diuji di `tests/test_download.py`. Tesnya membuat 8 dari 9 file CSV di folder sementara, lalu memastikan `validate_files` melempar `MissingFilesError` saat diberi daftar 9 nama yang diharapkan.
- `DownloadError`: belum diuji. Pseudocode Bagian 9 tidak mencakupnya, dan jalur gagal `download_dataset` belum pernah saya jalankan.
- Kode keluar (`$LASTEXITCODE`) setelah run yang gagal: belum dicek. `sys.exit(1)` di `main.py` seharusnya menghasilkan nilai 1, tetapi saya belum memeriksanya. Ini opsional.
