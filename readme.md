This folder contains a ETL pipeline to Extract JSON FILE from Sharepoint ,Transform(Filtering,cleaning,Mapping,Dedupliction,Derivation,Enrichment) and then load to a CSV file.


The main.py file has main function ,which calls the extract(),transform(),load_csv 

After extraction,apply transformations on dataframe

Transform() includes
Filtering:
to filter the transactions where sales amount is greater than 50

use explode and create separate dataframes for cor customer and product
cleaning:
to remove extra spaces from product_name
to remove rows with null values in product_name and customer_id

Dedupliction:
to remove duplicates in transaction_id and sale_date

Derivation:
to create new column sale_category based on sale amount 
Enrichment:
to create new column discount_eligible based on sale amount 

merge the dataframes df,customer_df,,product_df 

load the dataframe to csv.
