import sys
import os

#path setting
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

from src.ingestion.fetch_crypto_api import main as fetch_data
from src.processing.data_cleaning import main as clean_data
from src.ingestion.load_to_db import load_data

def run_pipeline():
    print("Strating Crypto Data Pipeline")

    print("Fetching Data from API")
    fetch_data()
    print("Data ingestion Completed")

    print("Cleaning Data")
    clean_data()
    print("Data Cleaning Completed")

    print("Loading data to the data base")
    load_data()
    print("Data sucessfully updated to the data base")

if __name__ =="__main__":
        run_pipeline()
