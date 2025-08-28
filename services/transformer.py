import numpy as np
import pandas as pd
from .formatter import price_formatter
from .categorizer import categorize_price

def transform_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    year_columns = [col for col in df.columns if col not in ['Brand', 'Code', 'Model']]
    df[year_columns] = df[year_columns].applymap(price_formatter)

    melted = df.melt(
        id_vars=['Brand', 'Code', 'Model'],
        value_vars=year_columns,
        var_name='Year',
        value_name='Price'
    )

    melted = melted.loc[(melted['Price'].notna()) & (melted['Price'] > 0)].copy()

    melted['Category'] = melted['Price'].apply(categorize_price).astype(int)
    melted['Year'] = melted['Year'].astype(int)

    result = melted[['Model', 'Brand', 'Code', 'Year', 'Price', 'Category']]
    result = result.reset_index(drop=True)
    result['vehicle_name'] = 'Car'

    result = result.rename(columns={
        'vehicle_name': 'vehicle',
        'Brand': 'brand',
        'Model': 'model',
        'Year': 'year',
        'Price': 'price',
        'Code': 'code',
        'Category': 'category'
    })[['vehicle', 'brand', 'model', 'year', 'price', 'code', 'category']]

    result['price'] = result['price'].astype(np.int64)
    result['year'] = result['year'].astype(np.int64)
    result['category'] = result['category'].astype(np.int64)
    result = result.astype(str)

    return result