import pandas as pd

def load_data(path):
    data = pd.read_csv(path)
    return data

def clean_data(data):

    # keep pollution columns
    data = data[['PM2.5','PM10','NO2','SO2','CO','O3']]

    # remove missing values
    data = data.dropna()

    return data