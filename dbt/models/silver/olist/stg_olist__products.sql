with source_data as (
    select * from {{ source('olist', 'olist_products_dataset') }}
),

cleaned as (
    select
        {{ clean_text('product_id') }}                         as product_id,
        lower({{ clean_text('product_category_name') }})       as product_category_name,
        {{ safe_cast_integer('product_name_lenght') }}         as product_name_length,
        {{ safe_cast_integer('product_description_lenght') }}  as product_description_length,
        {{ safe_cast_integer('product_photos_qty') }}          as product_photos_qty,
        {{ safe_cast_integer('product_weight_g') }}            as product_weight_g,
        {{ safe_cast_integer('product_length_cm') }}           as product_length_cm,
        {{ safe_cast_integer('product_height_cm') }}           as product_height_cm,
        {{ safe_cast_integer('product_width_cm') }}            as product_width_cm,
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