with source_data as (
    select * from {{ source('olist', 'product_category_name_translation') }}
),
cleaned as (
    select
        {{ clean_text('product_category_name', case='lower') }} as product_category_name,
        {{ clean_text('product_category_name_english', case='lower') }} as product_category_name_english,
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
