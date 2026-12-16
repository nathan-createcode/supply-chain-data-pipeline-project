with source_data as (
    select * from {{ source('olist', 'olist_customers_dataset') }}
),

cleaned as (
    select
        {{ clean_text('customer_id') }}                    as customer_id,
        {{ clean_text('customer_unique_id') }}             as customer_unique_id,
        {{ clean_text('customer_zip_code_prefix') }}       as customer_zip_code_prefix,
        lower({{ clean_text('customer_city') }})           as customer_city,
        upper({{ clean_text('customer_state') }})          as customer_state,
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