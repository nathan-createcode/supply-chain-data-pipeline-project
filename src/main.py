from src.logger import get_logger
from src.config import load_settings
from src.download import download_dataset, validate_files, DownloadError, MissingFilesError, FOLDER_TUJUAN, NAMA_FILE_DIHARAPKAN
from src.database import database_engine
from src.loader import load_file_to_bronze
from src.reader import CHUNK_SIZE
import sys

def main():
    logger = get_logger(__name__)
    logger.info("Pipeline Bronze Dimulai!")
    settings = load_settings()

    try:
        download_dataset(FOLDER_TUJUAN)
        daftar_file = validate_files(FOLDER_TUJUAN, NAMA_FILE_DIHARAPKAN)
    except (DownloadError, MissingFilesError) as e:
        logger.error(f"Hentikan Program {e}")
        print("Program dihentikan karena ada masalah")
        sys.exit(1)

    with database_engine(settings) as engine:
        ringkasan = []

        for path_file in daftar_file:
            try:
                total = load_file_to_bronze(path_file, engine, CHUNK_SIZE)
                ringkasan.append(f"{path_file.name}, {total}, sukses")
            except Exception as e:
                logger.error(f"{path_file.name} | {e}")
                sys.exit(1)

    teks_ringkasan = "\n".join(ringkasan)
    logger.info(f"Pipeline bronze selesai | \n{teks_ringkasan}")

if __name__ == "__main__":
    main()