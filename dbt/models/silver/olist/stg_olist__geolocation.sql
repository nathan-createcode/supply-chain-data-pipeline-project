with source_data as (
    select * from {{ source('olist', 'olist_geolocation_dataset') }}
),

cleaned as (
    select
        {{ clean_text('geolocation_zip_code_prefix') }}                          as geolocation_zip_code_prefix,
        {{ safe_cast_numeric('geolocation_lat', 18, 15) }}::double precision     as geolocation_lat,
        {{ safe_cast_numeric('geolocation_lng', 18, 15) }}::double precision     as geolocation_lng,
        lower({{ clean_text('geolocation_city') }})                              as geolocation_city,
        upper({{ clean_text('geolocation_state') }})                             as geolocation_state,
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
        {{ dbt_utils.generate_surrogate_key([
            'geolocation_zip_code_prefix',
            'geolocation_lat',
            'geolocation_lng',
            'geolocation_city',
            'geolocation_state'
        ]) }} as geolocation_sk,
        '{{ run_started_at }}'::timestamptz as _silver_loaded_at
    from deduplicated
)

select * from final