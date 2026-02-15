AgriData-Explorer analyzes Indian agricultural data using Python, Exploratory Data Analysis (EDA), Machine Learning, and Power BI to identify crop trends, yield efficiency, and regional disparities.

Tech Stack

Python, Pandas, NumPy, Matplotlib, Plotly, Seaborn, Scikit-learn, Power BI

Outcome

Interactive dashboards for crop production trends, ML-based yield prediction for major crops, exportable CSV for Power BI visualization.

Project Structure

AgriData-Explorer/

data/

raw/ : Original raw datasets (agriculture_data.csv)

cleaned/ : Cleaned and transformed datasets (clean_agriculture_data.csv, cropwise_agriculture_data.csv)

notebooks/ : Jupyter notebooks for EDA (eda_analysis.ipynb)

src/ : Source Python scripts (data_cleaning.py, data_transform.py, eda.py, ml_yield_prediction.py)

powerbi/ : Power BI dashboards (AgriData_Explorer.pbix)

requirements.txt : Python dependencies

run_pipeline.py : Runs full pipeline end-to-end

README.md

Installation

Clone the repository, create a Python virtual environment, and install dependencies:


cd AgriData-Explorer
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows
pip install -r requirements.txt

How the Project Works

Data Cleaning: src/data_cleaning.py reads the raw CSV (data/raw/agriculture_data.csv), cleans missing values, fixes column names, and exports data/cleaned/clean_agriculture_data.csv. Run with python src/data_cleaning.py.

Data Transformation: src/data_transform.py aggregates, filters, and prepares crop-wise data for analysis and ML, exporting data/cleaned/cropwise_agriculture_data.csv. Run with python src/data_transform.py.

Exploratory Data Analysis: src/eda.py or notebooks/eda_analysis.ipynb generates insights and visualizations including crop trends by state/district, production comparisons, and top producers for different crops. Run the script with python src/eda.py or run the notebook with jupyter notebook notebooks/eda_analysis.ipynb. Plots are saved in eda_plots/ or displayed inline in the notebook.

Machine Learning Yield Prediction: src/ml_yield_prediction.py trains a Random Forest Regressor on crop data, predicts yields (predicted_yield) and recommended yields (expected_yield), and exports data/cleaned/ml_yield_predictions.csv. Run with python src/ml_yield_prediction.py.

Power BI Dashboard: Open powerbi/AgriData_Explorer.pbix in Power BI and load ml_yield_predictions.csv or cleaned data for interactive visualization.

Run Full Pipeline: run_pipeline.py executes all steps automatically: cleaning raw data, transforming it, running EDA, training the ML model, and exporting predictions. Run with python run_pipeline.py.

Outputs

Cleaned Data: data/cleaned/clean_agriculture_data.csv, Cropwise Data for ML: data/cleaned/cropwise_agriculture_data.csv, EDA Plots: eda_plots/, ML Predictions CSV: data/cleaned/ml_yield_predictions.csv, Power BI Dashboard: powerbi/AgriData_Explorer.pbix.

Recommended Workflow

Add raw dataset to data/raw/, run run_pipeline.py to execute all steps automatically, inspect eda_plots/ and ml_yield_predictions.csv, then load predictions in Power BI for interactive dashboards. AgriData-Explorer is ready for full agricultural data analysis, visualization, and yield prediction.  


#run commad
py -3.9 -m venv venv
venv\Scripts\activate

1.python run_pipeline.py 
# data/cleaned/clean_agriculture_data.csv    and data/cleaned/cropwise_agriculture_data.csv

2.python src/eda.py 
# This opens:

# Bar chart → top rice producing states

# Line chart → sugarcane trend over years

3.python src/ml_yield_prediction.py 
 # analy files and crete a img eda.file 

