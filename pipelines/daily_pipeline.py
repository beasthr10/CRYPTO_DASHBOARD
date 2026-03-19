import sys
import os

#path setting
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))



from src.ingestion.fetch_crypto_api import main as fetch_data
from src.processing.data_cleaning import main as clean_data
from src.ingestion.load_to_db import load_data
from src.utils.logger import get_logger


logger = get_logger("crypto_pipeline")

def run_pipeline():
    try:
        logger.info("Strating Crypto Data Pipeline")

        logger.info("Fetching Data from API")
        fetch_data()
        logger.info("Data ingestion Completed")

        logger.info("Cleaning Data")
        clean_data()
        logger.info("Data Cleaning Completed")

        logger.info("Loading data to the data base")
        load_data()
        logger.info("Data sucessfully updated to the data base")

    except Exception as e:
         logger.error(f"pipeline failed: {e}")

if __name__ =="__main__":
        run_pipeline()
