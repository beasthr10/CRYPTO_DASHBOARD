import pandas as pd
import glob

#loading the latest csv and reading into pandas dataframe 
def load_latest_csv():
    files = glob.glob("data/processed/*.csv")
    latest_file = max(files)
    df = pd.read_csv(latest_file)
    return df

# Taking only required columns and renaming the cols for easy understanding
def clean_crypto_data(df):
    selected_columns = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "market_cap_rank",
        "total_volume",
        "price_change_percentage_24h",
        "high_24h",
        "low_24h"
    ]

    df = df[selected_columns]
    df = df.rename(columns={
        "id": "coin_id",
        "current_price":"price_inr",
        "total_volume":"volume_24h",
        "price_change_percentage_24h":"change_24h"})
    return df
# Saving the clean data set to the Hard Disk
def save_clean_data(df):
    df.to_csv("data/processed/crypto_cleaned.csv",index=False)
    print("Clean dataset saved.")

def main():
    df = load_latest_csv()
    cleaned_df = clean_crypto_data(df)
    save_clean_data(cleaned_df)

if __name__ =="__main__":
    main()
# Implemented a two-layer data pipeline where raw API responses are preserved as JSON 
# Then cleaned datasets are transformed into analytics-ready tables.
