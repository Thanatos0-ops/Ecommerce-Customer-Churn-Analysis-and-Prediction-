import kaggle 

# Automatically use the kaggle.json crediential to authticate the api key
kaggle.api.authenticate()

# Download and Extact dataset
kaggle.api.dataset_download_files('ankitverma2010/ecommerce-customer-churn-analysis-and-prediction', path="data/raw", unzip=True)

# Download Metadata
kaggle.api.dataset_metadata('ankitverma2010/ecommerce-customer-churn-analysis-and-prediction', path="data/metadata")


