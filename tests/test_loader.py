import pandas as pd
from datetime import datetime, timezone
from src.loader import table_name_from_file
from src.reader import add_metadata

WAKTU_SIMULASI = datetime(2026, 1, 1, tzinfo=timezone.utc)

def test_table_name_from_file_menghapus_akhiran_csv():
    hasil = table_name_from_file("olist_orders_dataset.csv")
    assert hasil == "olist_orders_dataset"

def test_add_metadata_menambah_dua_kolom_tanpa_mengubah_df_asli():
    df_asli = pd.DataFrame({"nama": ["cecep", "agus", "budi"]})
    hasil = add_metadata(df_asli, "contoh.csv", WAKTU_SIMULASI)
    assert "_source_file" not in df_asli
    assert "_source_file" in hasil.columns
    assert "_ingested_at" in hasil.columns
    assert (hasil["_source_file"] == "contoh.csv").all()
    assert (hasil["_ingested_at"] == WAKTU_SIMULASI).all()