import pandas as pd

def clean_data(df):
    df = df.dropna()
    df.columns = [col.strip().lower() for col in df.columns]
    return df

if _name_ == '_main_':
    print('Data cleaning module loaded successfully')
