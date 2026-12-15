select
    {{ clean_text("'  Sao Paulo  '", case="lower") }} as t1,
    {{ clean_text("'   '") }} as t2,
    {{ safe_cast_integer("'58.0'") }} as i1,
    {{ safe_cast_integer("'abc'") }} as i2,
    {{ safe_cast_numeric("'129.90'") }} as n1,
    {{ safe_cast_numeric("'12,5'") }} as n2,
    {{ safe_cast_timestamp("'2017-10-02 10:56:33'") }} as ts1,
    {{ safe_cast_timestamp("'bukan tanggal'") }} as ts2
