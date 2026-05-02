{{
  config({    
    "materialized": "ephemeral",
    "database": "raghav",
    "schema": "default"
  })
}}

WITH s1 AS (

  SELECT * 
  
  FROM {{ ref('s1')}}

),

Reformat_1 AS (

  SELECT * 
  
  FROM s1 AS in0

),

DataCleansing_1 AS (

  {{
    prophecy_basics.DataCleansing(
      ['Reformat_1'], 
      [
        { "name": "idf_pers_ods", "dataType": "Bigint" }, 
        { "name": "saldo_final_activo_pesos", "dataType": "Decimal(15, 4)" }, 
        { "name": "saldo_final_pasivo_pesos", "dataType": "Decimal(14, 4)" }, 
        { "name": "saldo_medio_activo_pesos", "dataType": "Decimal(15, 4)" }, 
        { "name": "saldo_medio_pasivo_pesos", "dataType": "Decimal(14, 4)" }, 
        { "name": "resultado_contable", "dataType": "Decimal(14, 4)" }, 
        { "name": "large_num", "dataType": "Float" }
      ], 
      'Keep original', 
      [], 
      false, 
      'NA', 
      false, 
      0, 
      false, 
      false, 
      false, 
      false, 
      false, 
      false, 
      false, 
      false, 
      '1970-01-01', 
      false, 
      '1970-01-01 00:00:00.0'
    )
  }}

)

SELECT *

FROM DataCleansing_1
