import pandas as pd
import os
from src.logger import get_logger
from typing import Iterator
from datetime import datetime

CHUNK_SIZE = 50000
logger = get_logger(__name__)

def read_csv_in_chunks(path_file:str, ukuran_potongan:int) -> Iterator[pd.DataFrame]:
    logger.info("mulai membaca %s", os.path.basename(path_file))
    for potongan in pd.read_csv(path_file, dtype=str, chunksize=ukuran_potongan):
        yield potongan

def add_metadata(df:pd.DataFrame, nama_file:str, waktu_load:datetime) -> pd.DataFrame:
    salinan = df.copy()
    salinan["_source_file"] = nama_file
    salinan["_ingested_at"] = waktu_load
    return salinan

