import pandas as pd

def extract ():
    df_orders = pd.read_csv("./data/raw/olist_orders_dataset.csv")
    df_customers = pd.read_csv("./data/raw/olist_customers_dataset.csv")
    df_order_items = pd.read_csv("./data/raw/olist_order_items_dataset.csv")
    df_products = pd.read_csv("./data/raw/olist_products_dataset.csv")

    return df_orders, df_customers, df_order_items, df_products


def transform(df_orders, df_customers, df_order_items, df_products):
    columns_date = ['order_purchase_timestamp', 'order_approved_at', 'order_delivered_carrier_date', 'order_delivered_customer_date', 'order_estimated_delivery_date']
    for column in columns_date:
        df_orders[column] = pd.to_datetime(df_orders[column], errors='coerce')

    df_orders['tempo_entrega_dias'] = (df_orders['order_delivered_customer_date'] - df_orders['order_purchase_timestamp']).dt.days
    df_orders['mes_compra'] = df_orders['order_purchase_timestamp'].dt.month
    df_orders['ano_compra'] = df_orders['order_purchase_timestamp'].dt.year

    df_merge_orders_customers = pd.merge(df_orders, df_customers, on='customer_id', how='inner')
    df_merge_orders_customers_items = pd.merge(df_merge_orders_customers, df_order_items, on='order_id', how='inner')
    df_final = pd.merge(df_merge_orders_customers_items, df_products, on='product_id', how='inner')

    return df_final

def load (df_final):
    df_final.to_parquet("./data/processed/olist_final_dataset.parquet", index=False)

if __name__ =="__main__":
    df_orders, df_customers, df_order_items, df_products = extract()
    print(df_orders.shape) 
    print(df_customers.shape)
    print(df_order_items.shape)
    print(df_products.shape)

    print("Transformando os dados...")
    df_final = transform(df_orders, df_customers, df_order_items, df_products)
    print(df_final.dtypes)

    print("Carregando os dados...")
    load(df_final)
