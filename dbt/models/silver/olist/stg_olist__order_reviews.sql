with source_data as (
    select * from {{ source('olist', 'olist_order_reviews_dataset') }}
),

cleaned as (
    select
        {{ clean_text('review_id') }}                           as review_id,
        {{ clean_text('order_id') }}                            as order_id,
        {{ safe_cast_integer('review_score') }}                 as review_score,
        {{ clean_text('review_comment_title') }}                as review_comment_title,
        {{ clean_text('review_comment_message') }}              as review_comment_message,
        {{ safe_cast_timestamp('review_creation_date') }}       as review_creation_date,
        {{ safe_cast_timestamp('review_answer_timestamp') }}    as review_answer_timestamp,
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
        (count(*) over (partition by review_id, order_id)) > 1 as is_duplicate_key,
        '{{ run_started_at }}'::timestamptz as _silver_loaded_at
    from deduplicated
)

select * from final