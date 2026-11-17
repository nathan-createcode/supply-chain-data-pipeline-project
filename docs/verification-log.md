## 8.1 Rekonsiliasi jumlah baris

- Kamu menulis `scripts/reconcile.py` sendiri: `count_file_rows`, `count_table_rows`, dan `main`.
- Perbaikan yang kamu buat: `len(potongan)` (bukan `potongan`), `return` di luar loop, nama tabel lewat f-string `{nama_tabel}`, dan judul kolom lewat `print` teks biasa.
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
- **Password salah:** pipeline tetap sukses semua, padahal `.env` terbukti tersimpan. Penyebabnya **dugaan**: PostgreSQL lokal tidak memeriksa password untuk koneksi dari `localhost`. Kita belum melihat pengaturan servernya.
- **Port salah (5999):** berhasil. Program berhenti sendiri dengan baris `ERROR ... Connection refused`, tercatat di terminal dan di `logs/pipeline.log`. Tidak ada log "selesai" yang berpura-pura sukses, dan `engine ditutup` tetap muncul.
- **Dikembalikan ke normal:** run terakhir 9 file "sukses".

## Hal-hal yang ditemukan di sepanjang jalan

- **Tutorial kurang tepat** di tiga tempat: perintah `python scripts/reconcile.py`, kalimat "semua `text`" di 8.2.1, dan uji password salah (tidak bisa memicu kegagalan di komputermu).
- **`logs/*.log` tidak tampil di Explorer**, tapi filenya ada dan berfungsi. Penyebabnya pola `**/*.log` di **Files: Exclude** (bukan `.gitignore`). Baca lognya lewat terminal: `Get-Content logs\pipeline.log -Tail 10`. Menghapus pola itu opsional.
- Ada file lama `logs/log.pipeline.log` (nama terbalik, sisa September). Tidak mengganggu.
- Judul kolom di `reconcile.py` masih tertulis `nama_table`. Kosmetik.

