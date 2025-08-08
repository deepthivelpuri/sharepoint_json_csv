import pandas as pd


def filter(df):
    for r,_ in df :
       if df['sale_amount']>50.00:
           new_df=new_df.append(r)


#def derivation(df):
    #for r,_ in df :
       #case:
           #when 50<df['sale_amount'] and df['sale_amount']<100 df['sale_category']='Budget' 
           #when 100<df['sale_amount'] and df['sale_amount']<300 df['sale_category']='Mid-Range' 
           #when df['sale_amount'] and df['sale_amount']<300 df['sale_category']='Premium' 
       
    
def enrichment(df):
    for r,_ in df :
        if df['sale_amount']>200:
            df['discount_eligible']='Yes'
        else :
            df['discount_eligible']='No'



        
def transform(df):

    df.json_normalise( collide='records',sep='_')

    #to filter the transactions where sales amount is greater than 50
    df.apply(filter(df))
    
    #use explode and create separate dataframes for for customer and product
    customer_df=customer_df['transaction_id',"customer_id","customer_name"].explode(df['customer'])
    product_df=product_df["product_name","category"].explode(df['product'])
    
    #to remove rows with null values in product_name and customer_id
    product_df=product_df.dropna(subset='product_name')
    customer_df=customer_df.dropna(subset='customer_id')

    #to remove extra spaces from product_name
    product_df=product_df.trim(product_df['product_name'])
    product_df=product_df['product_name'].upper()
     
    #drop the customer and product cols
    df=df.drop(col="customer")
    df=df.drop(col="product")
    
    #to standardise sale_date
    df=df['sale_date'].to_date('YYYY-MM-DD')
    df=df['sale_date'].to_decimal()

    #to remove duplicates in transaction_id and sale_date
    df=df.drop_duplicates(col="transaction_id")
    df=df.drop_duplicates(col="sale_date")

    # to create new columns sale_category and discount_eligible
    #df=df.apply(derivation(df))
    df=df.apply(enrichment(df))
    
    #merge the dataframes df,customer_df,,product_df 
    semi_df=pd.merge(df,customer_df,how='inner',on='transaction_id')
    final_df=pd.merge(semi_df,product_df,how='inner',on='transaction_id')

    return final_df