import pandas as pd

def list_products(products: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    orders = orders[
        (orders['order_date'] >= '2020-02-01') &
        (orders['order_date'] < '2020-03-01')
    ]

    df = products.merge(orders, on='product_id')

    result = df.groupby(
        ['product_id', 'product_name'],
        as_index=False
    ).agg(
        unit=('unit', 'sum')
    )

    return result[result['unit'] >= 100][['product_name', 'unit']]