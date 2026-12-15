{% macro clean_text(ekspresi, case = "none") %}
  {% set hasil = "nullif(btrim(" ~ ekspresi ~ ", E' \t\r\n'), '')" %}
  {% if case == "lower" %}
    {% set hasil = "lower(" ~ hasil ~ ")" %}
  {% endif %}
  {% if case == "upper" %}
    {% set hasil = "upper(" ~ hasil ~ ")" %}
  {% endif %}
  {{ return(hasil) }}
{% endmacro %}