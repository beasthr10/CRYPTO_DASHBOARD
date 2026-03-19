import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))
from config.db_config import DB_CONFIG

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pandas as pd
from sqlalchemy import create_engine
import glob



#Retriving the file from the Processed data(Clean)
def get_latest_clean_file():
    files = glob.glob("data/processed/crypto_cleaned.csv")
    return files[0]

# Loading data to data base from cleaned and proccessed CSV
def load_data():
    file = get_latest_clean_file()
    df = pd.read_csv(file)

    connection_string = f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    engine = create_engine(connection_string)

    df.to_sql(
        "crypto_prices",engine,if_exists="append",index=False,method="multi")

    print("Data loaded to data base successfully")

if __name__ =="__main__":
    load_data()