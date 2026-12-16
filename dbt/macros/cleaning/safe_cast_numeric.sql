{% macro safe_cast_numeric(ekspresi, precision=12, scale=2) %}
  {% set bersih = clean_text(ekspresi) %}
  {{ return("(case when " ~ bersih ~ " ~ '^-?[0-9]+(\.[0-9]+)?$'
                then (" ~ bersih ~ ")::numeric(" ~ precision ~ "," ~ scale ~ ") end)::numeric(" ~ precision ~ "," ~ scale ~ ")") }}
{% endmacro %}