with source_data as (
    select * from {{  source('olist', 'olist_sellers_dataset') }}
),
cleaned as (
    select
        {{ clean_text('seller_id') }} as seller_id,
        {{ clean_text('seller_zip_code_prefix') }} as seller_zip_code_prefix,
        {{ clean_text('seller_city', case ='lower') }} as seller_city,
        {{ clean_text('seller_state', case='upper') }} as seller_state,
        _source_file,
        _ingested_at
    from source_data
),
deduplicated as (
    select distinct * from cleaned
),
final as (
    select
        *,
        '{{ run_started_at }}'::timestamptz as _silver_loaded_at
    from deduplicated
)
select * from final