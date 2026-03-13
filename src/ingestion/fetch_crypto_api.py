import requests
import pandas as pd
import json
from datetime import datetime
import os

# API endpoint from coingecko

URL = "https://api.coingecko.com/api/v3/coins/markets"
PARAMS = {
    "vs_currency": "inr",
    "order": "market_cap_dec",
    "per_page": 50,
    "page":1,
    "sparkline": False
}

# API hit 
def fetch_crypto_data():
    response = requests.get(URL,params=PARAMS)

    if response.status_code != 200:
        raise Exception("API request failed")
    data = response.json()

    return data
# Saving raw json from API response to harddisk  
def save_raw_json(data):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"data/raw/crypto_raw_{timestamp}.json"

    os.makedirs("data/raw",exist_ok=True)
    with open(path,"w") as my_file:
        json.dump(data,my_file,indent=4)
        print(f"Raw JSON saved to {path}")

# Data conversion to Pandas Dataframe
def convert_to_dataframe(data):
    df = pd.DataFrame(data)
    return df

# Saving the CSV from the dataframe
def save_csv(df):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"data/processed/crypto_processed_{timestamp}.csv"
    os.makedirs("data/processed",exist_ok=True)
    df.to_csv(path,index=False)
    print(f"CSV saved to{path}")

def main():

    data = fetch_crypto_data()

    save_raw_json(data)

    df = convert_to_dataframe(data)

    save_csv(df)


if __name__ == "__main__":
    main()


# Python ingestion pipeline that pulls cryptocurrency market data from CoinGecko API, 
# stores raw JSON for reproducibility, transforms it using Pandas, 
# and persists cleaned datasets as CSV for analytics