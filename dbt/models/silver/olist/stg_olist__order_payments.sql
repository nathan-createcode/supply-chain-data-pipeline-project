with source_data as (
    select * from {{ source('olist', 'olist_order_payments_dataset') }}
),

cleaned as (
    select
        {{ clean_text('order_id') }}                      as order_id,
        {{ safe_cast_integer('payment_sequential') }}     as payment_sequential,
        lower({{ clean_text('payment_type') }})           as payment_type,
        {{ safe_cast_integer('payment_installments') }}   as payment_installments,
        {{ safe_cast_numeric('payment_value') }}          as payment_value,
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