{{
  config({    
    "materialized": "ephemeral",
    "database": "raghav",
    "schema": "default"
  })
}}

WITH CountRecords_1 AS (

  {{ DatabricksSqlBasics.DataCleansing() }}

)

SELECT *

FROM CountRecords_1
