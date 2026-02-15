from src.data_cleaning import clean_data
from src.data_transform import create_cropwise

clean_data(
    "data/raw/agriculture_data.csv",
    "data/cleaned/clean_agriculture_data.csv"
)

create_cropwise(
    "data/cleaned/clean_agriculture_data.csv",
    "data/cleaned/cropwise_agriculture_data.csv"
)

print("🚀 Pipeline completed successfully")
