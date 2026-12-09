from pathlib import Path
from kagglehub import dataset_download
from src.logger import get_logger

logger = get_logger(__name__)

HANDLE_DATASET = "olistbr/brazilian-ecommerce"
FOLDER_TUJUAN = Path(__file__).resolve().parent.parent / "data" / "raw"
NAMA_FILE_DIHARAPKAN = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv"
]

class DownloadError(Exception):
    pass

class MissingFilesError(Exception):
    pass

def download_dataset(folder_tujuan:Path) -> None:
    logger.info(f"Mulai unduh {HANDLE_DATASET}")
    try:
        dataset_download(HANDLE_DATASET, output_dir=str(folder_tujuan))
    except Exception as e:
        logger.error(f"PROSES DOWNLOAD GAGAL {e}")
        raise DownloadError("Terjadi kesalahan saat mengunduh file") from e
    logger.info("Unduhan selesai")

def validate_files(folder_tujuan:Path, nama_file_diharapkan:list) -> list[Path]:
    file_hilang = []
    for file_name in nama_file_diharapkan:
        path_file = folder_tujuan / file_name
        if not path_file.is_file():
            file_hilang.append(file_name)
    if len(file_hilang) > 0:
        logger.error(f"File hilang {file_hilang}")
        raise MissingFilesError(file_hilang)
    hasil = [folder_tujuan / file_name for file_name in nama_file_diharapkan if file_name not in file_hilang]
    return sorted(hasil)

"""
or you can use like this
hasil = []
for file_name in nama_file_diharapkan:
    if file_name not in file_hilang:
        hasil.append(folder_tujuan / file_name)
return sorted(hasil)
"""