{% macro safe_cast_timestamp(ekspresi) %}
  {% set bersih = clean_text(ekspresi) %}
  {{ return("case when " ~ bersih ~ " ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}$'
                then (" ~ bersih ~ ")::timestamp end") }}
{% endmacro %}