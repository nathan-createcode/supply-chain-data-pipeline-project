from pathlib import Path
from datetime import datetime, timezone
from src.logger import get_logger
from src.reader import read_csv_in_chunks, add_metadata
from sqlalchemy import Engine

logger = get_logger(__name__)

def table_name_from_file(nama_file: str) -> str:
    hasil = nama_file.removesuffix(".csv")
    return hasil

def load_file_to_bronze(path_file: Path, engine: Engine, ukuran_potongan: int) -> int:
    nama_tabel = table_name_from_file(path_file.name)
    nama_file = path_file.name
    waktu_load = datetime.now(timezone.utc)
    total = 0

    with engine.connect() as koneksi:
        for indeks, potongan in enumerate(read_csv_in_chunks(path_file, ukuran_potongan)):
            potongan = add_metadata(potongan, nama_file, waktu_load)
            if indeks == 0:
                potongan.to_sql(nama_tabel, koneksi, schema="bronze", if_exists="replace", index=False)
            else:
                potongan.to_sql(nama_tabel, koneksi, schema="bronze", if_exists="append", index=False)

            total += len(potongan)
            logger.info(f"Memuat {total}")
    logger.info(f"selesai nama_table:{nama_tabel} | total:{total}")
    return total

