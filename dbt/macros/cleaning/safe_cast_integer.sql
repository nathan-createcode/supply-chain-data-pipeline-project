{% macro safe_cast_integer(ekspresi) %}
  {% set bersih = clean_text(ekspresi) %}
  {{ return("case when " ~ bersih ~ " ~ '^-?[0-9]+(\.0+)?$'
                then (" ~ bersih ~ ")::numeric::integer end") }}
{% endmacro %}