with source_data as (
    select * from {{ source('olist', 'olist_order_items_dataset') }}
),

cleaned as (
    select
        {{ clean_text('order_id') }} as order_id,
        {{ safe_cast_integer('order_item_id') }} as order_item_id,
        {{ clean_text('product_id') }} as product_id,
        {{ clean_text('seller_id') }} as seller_id,
        {{ safe_cast_timestamp('shipping_limit_date') }} as shipping_limit_date,
        {{ safe_cast_numeric('price') }} as price,
        {{ safe_cast_numeric('freight_value') }} as freight_value,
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