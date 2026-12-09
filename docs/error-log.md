# Error Log — Stage 1 (Bronze)

## 2026-11-17 dan 2026-12-05 — ModuleNotFoundError saat menjalankan file dengan path
**Konteks:** Menjalankan `scripts/reconcile.py` (Bagian 8) dan
`tests/test_config.py` dengan tombol Run di VS Code (Bagian 9).
**Pesan error:** `ModuleNotFoundError: No module named 'src'`
**Yang dicoba:** `python scripts/reconcile.py` dan tombol Run di VS Code.
Keduanya gagal dengan pesan yang sama.
**Solusi:** Jalankan dari folder utama sebagai modul:
`python -m scripts.reconcile`, dan `python -m pytest -v` untuk tes.
**Pelajaran:** File yang mengimpor dari `src` tidak boleh dijalankan
dengan path atau tombol Run. Ingat ini setiap ada file baru di folder
selain `src/`.

## 2026-11-21 — Password salah, pipeline tetap sukses
**Konteks:** Uji kegagalan di langkah 8.3.
**Pesan error:** Tidak ada. Pipeline sukses semua padahal `DB_PASSWORD`
sengaja diubah.
**Yang dicoba:** Memastikan `.env` benar-benar tersimpan, lalu memeriksa
aturan autentikasi server dengan
`SELECT type, address, auth_method FROM pg_hba_file_rules`.
**Solusi:** Penyebab ditemukan: aturan pertama untuk `127.0.0.1` dan
`::1` bernilai `trust`, jadi password tidak ditanyakan. Uji kegagalan
diganti dengan port salah (5999), yang berhenti dengan
`Connection refused` dan tercatat di log. Pengaturan server tidak saya
ubah.
**Pelajaran:** Tutorial bisa tidak cocok dengan lingkungan sendiri.
Cari bukti penyebabnya sebelum menyimpulkan. `trust` hanya aman untuk
mesin belajar lokal.

## 2026-12-05 — Tes gagal DID NOT RAISE hanya saat dijalankan berurutan
**Konteks:** `tests/test_config.py`, tes `load_settings` dengan
`DB_PASSWORD` hilang.
**Pesan error:** `DID NOT RAISE <class 'ValueError'>`
**Yang dicoba:** Menjalankan tes itu sendirian: lulus. Menjalankannya
setelah tes pertama: gagal.
**Solusi:** Menambahkan `monkeypatch.delenv("DB_PASSWORD", raising=False)`
sehingga keempat tes (saat itu) lulus berurutan. Penyebabnya masih
dugaan: `load_dotenv` di tes pertama meninggalkan `DB_PASSWORD` di
environment. Belum saya periksa langsung.
**Pelajaran:** Hasil tes tidak boleh bergantung pada urutan. Tes yang
lulus sendirian belum tentu benar.