import pytest
from src.config import load_settings

def test_load_settings_berhasil_dengan_env_lengkap(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "DB_HOST=semuanya\n"
        "DB_PORT=789\n"
        "DB_NAME=rahasia\n"
        "DB_USER=disini\n"
        "DB_PASSWORD=888\n"
    )
    hasil = load_settings(env_file)
    assert hasil.host == "semuanya"
    assert hasil.port == 789
    assert hasil.name == "rahasia"
    assert hasil.user == "disini"
    assert hasil.password == "888"

def test_load_settings_gagal_jika_satu_variabel_hilang(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "DB_HOST=semuanya\n"
        "DB_PORT=789\n"
        "DB_NAME=rahasia\n"
        "DB_USER=disini\n"
    )
    monkeypatch.delenv("DB_PASSWORD", raising=False)
    with pytest.raises(ValueError):
        load_settings(env_file)