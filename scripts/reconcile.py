from pathlib import Path
from sqlalchemy import text, Engine
from src.logger import get_logger
from src.config import load_settings
from src.download import FOLDER_TUJUAN, NAMA_FILE_DIHARAPKAN, validate_files
from src.reader import read_csv_in_chunks, CHUNK_SIZE
from src.database import database_engine
from src.loader import table_name_from_file


def count_file_rows(path_file: Path, ukuran_potongan: int) -> int:
    total = 0
    for potongan in read_csv_in_chunks(path_file, ukuran_potongan):
        total += len(potongan)
    return total

def count_table_rows(engine: Engine, nama_tabel: str) -> int:
    with engine.connect() as koneksi:
        hasil = koneksi.execute(text(f"SELECT COUNT(*) FROM bronze.{nama_tabel}"))
        angka_tunggal = hasil.scalar()
    return angka_tunggal

def main():
    logger = get_logger(__name__)
    settings = load_settings()
    daftar_file = validate_files(FOLDER_TUJUAN, NAMA_FILE_DIHARAPKAN)
    baris_hasil = []

    with database_engine(settings) as engine:
        for path_file in daftar_file:
            nama_tabel = table_name_from_file(path_file.name)
            hitung_file = count_file_rows(path_file, CHUNK_SIZE)
            hitung_tabel = count_table_rows(engine, nama_tabel)
            status = "COCOK" if hitung_file == hitung_tabel else "TIDAK COCOK"
            baris_hasil.append(f"{nama_tabel} | {hitung_file} | {hitung_tabel} | {status}")

    print("nama_table | hitung_file | hitung_tabel | status")
    print("\n".join(baris_hasil))

if __name__ == "__main__":
    main()