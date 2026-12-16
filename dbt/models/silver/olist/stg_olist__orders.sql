{% set daftar_kolom_waktu = [
    'order_purchase_timestamp',
    'order_approved_at',
    'order_delivered_carrier_date',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
] %}

with source_data as (
    select * from {{ source('olist', 'olist_orders_dataset') }}
),

cleaned as (
    select
        {{ clean_text('order_id') }} as order_id,
        {{ clean_text('customer_id') }} as customer_id,
        lower({{ clean_text('order_status') }}) as order_status,
        {% for nama in daftar_kolom_waktu %}
        {{ safe_cast_timestamp(nama) }} as {{ nama }},
        {% endfor %}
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
        coalesce(
            (order_approved_at < order_purchase_timestamp)
            or (order_delivered_carrier_date < order_approved_at)
            or (order_delivered_customer_date < order_delivered_carrier_date)
            or (order_delivered_customer_date < order_purchase_timestamp)
            or (order_estimated_delivery_date < order_purchase_timestamp),
            false
        ) as has_timestamp_anomaly,
        '{{ run_started_at }}'::timestamptz as _silver_loaded_at
    from deduplicated
)

select * from final