SELECT
    cast(customer_id as integer) as customer_id,
    trim(first_name) as first_name,
    trim(last_name) as last_name,
    upper(trim(city)) as city
    
FROM {{ ref('raw_customers') }}