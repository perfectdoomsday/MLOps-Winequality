# Setting Up
- Clone the project in your local folder using `git clone https://github.com/perfectdoomsday/MLOps-Winequality.git` in cmd or Powershell if you wish to use it as-it-is.

To create a new project:
- Initialize and activate virtual env
- Run `pip install -r requirements.txt`
- Run `template.py` from root directory to create a project template.

# End to End Data Science Project (MLOps-Winequality)

### Workflows--ML Pipeline

1. Data Ingestion
2. Data Validation -> -> Update schema.yaml
3. Data Transformation-- Feature Engineering,Data Preprocessing
4. Model Trainer
5. Model Evaluation- MLFLOW, Dagshub

## Workflows(for each pipeline) - Followed Agile methodology

1. Update config.yaml
2. Update schema.yaml
3. Update params.yaml
4. Update the entity
5. Update the configuration manager in src config
6. Update the components
7. Update the pipeline 
8. Update the main.py

Notes:

In `datascience` > `utils` > `common.py`:
``from box import ConfigBox``

Used for accessing dicts key-values  
- which can usually be accessed by dict['key1']
- Allows dict.key1

``from ensure import EnsureAnnotations``

## Use of each Research notebook:
1. Data Ingestion: Downloads the Red Wine Quality dataset from a configured URL, extracts the ZIP file, and stores the raw CSV data locally for further processing.

2. Data Validation: Loads the wine quality dataset, checks its structure and missing values, and validates whether all dataset columns match the predefined schema.

3. Data Transformation: Loads the validated dataset and splits it into 75% training and 25% testing datasets, saving both as separate CSV files.

4. Model Trainer: Trains an ElasticNet regression model using the training dataset, separating input features from the target variable, and saves the trained model as a serialized file using Joblib.

5. Model Evaluation: Evaluates the trained ElasticNet model on the test dataset by calculating RMSE, MAE, and R² scores, saves the evaluation metrics locally as a JSON file, and logs model parameters, performance metrics, and the trained model to MLflow (DagsHub).