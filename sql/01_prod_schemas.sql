-- Membuat schema produksi untuk hasil dbt target prod (silver dan gold).
-- Aman dijalankan ulang: schema yang sudah ada dilewati.

create schema if not exists silver AUTHORIZATION data_engineer;
create SCHEMA if not exists gold AUTHORIZATION data_engineer;