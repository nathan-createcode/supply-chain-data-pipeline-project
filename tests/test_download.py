import pytest
from src.download import validate_files, MissingFilesError, NAMA_FILE_DIHARAPKAN

def test_validate_files_sukses_jika_semua_file_ada(tmp_path):
    for nama_file in NAMA_FILE_DIHARAPKAN:
        (tmp_path / nama_file).touch()
    hasil = validate_files(tmp_path, NAMA_FILE_DIHARAPKAN)
    assert len(hasil) == 9

def test_validate_files_gagal_jika_ada_file_hilang(tmp_path):
    delapan_file_saja = [f for f in NAMA_FILE_DIHARAPKAN if f != "product_category_name_translation.csv"]
    for nama_file in delapan_file_saja:
        (tmp_path / nama_file).touch()
    with pytest.raises(MissingFilesError):
        validate_files(tmp_path, NAMA_FILE_DIHARAPKAN)