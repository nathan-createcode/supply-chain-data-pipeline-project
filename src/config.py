import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

# 1. Definisikan DatabaseSettings DULU di bagian atas
@dataclass(frozen=True)
class DatabaseSettings:
    host: str
    port: int
    name: str
    user: str
    password: str

    def __repr__(self) -> str:
        return (
            f"DatabaseSettings(host='{self.host}', port={self.port}, "
            f"name='{self.name}', user='{self.user}', password='***')"
        )

# 2. Baru buat fungsi load_settings di bawahnya
def load_settings(env_file: Optional[str] = None) -> DatabaseSettings:
    """Memuat dan memvalidasi konfigurasi database dari file .env"""

    # 1. Muat isi file .env ke environment variables
    if env_file:
        load_dotenv(dotenv_path=env_file)
    else:
        load_dotenv()

    required_vars = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]
    missing = []
    env_data = {}

    for var in required_vars:
        value = os.getenv(var)
        if not value or value.strip() == "":
            missing.append(var)
        else:
            env_data[var] = value

    if missing:
        raise ValueError(
            f"Konfigurasi database tidak lengkap. Variabel berikut hilang atau kosong: {', '.join(missing)}"
        )

    try:
        port = int(env_data["DB_PORT"])
    except ValueError:
        raise ValueError(
            f"Format DB_PORT tidak valid: '{env_data['DB_PORT']}'. Port harus berupa bilangan bulat."
        )

    return DatabaseSettings(
        host=env_data["DB_HOST"],
        port=port,
        name=env_data["DB_NAME"],
        user=env_data["DB_USER"],
        password=env_data["DB_PASSWORD"]
    )