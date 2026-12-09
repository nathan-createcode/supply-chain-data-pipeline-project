CREATE ROLE data_engineer WITH PASSWORD <PASSWORD>
CREATE DATABASE supply_chain_data_pipeline OWNER data_engineer
CREATE SCHEMA bronze AUTHORIZATION data_engineer