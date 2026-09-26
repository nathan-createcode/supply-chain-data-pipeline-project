import logging
from pathlib import Path

def get_logger(nama:str) -> logging.Logger:
    """Membuat dan mengkonfigurasi logger untuk aplikasi."""

    # 1. Tentukan folder logs = (folder root project) / "logs"; buat jika belum ada
    #Path(__file__).resolve().parent.parent mengambil root directory project

    root_dir = Path(__file__).resolve().parent.parent
    logs_dir = root_dir / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)

    # 2. Ambil logger dengan nama itu
    logger = logging.getLogger(nama)

    # 3. Jika logger belum punya handler (mencegah duplicate log / duplikasi pesan)
    if not logger.handlers:
        # Atur level utama logger ke DEBUG
        logger.setLevel(logging.DEBUG)

        # Buat handler layar (Console/Terminal), level INFO
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # Buat handler file (logs/pipeline.log0), level DEBUG
        log_file_path = logs_dir / "pipeline.log"
        print(log_file_path)
        file_handler = logging.FileHandler(log_file_path, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)

        # Pasang format yang sama: waktu | level | nama | pesan
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # Pasang kedua handler ke logger
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    # 4. Kembalikan logger
    return logger
