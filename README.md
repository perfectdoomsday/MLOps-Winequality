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

## Workflows - Followed Agile methodology

1. Update config.yaml
2. Update schema.yaml
3. Update params.yaml
4. Update the entity
5. Update the configuration manager in src config
6. Update the components
7. Update the pipeline 
8. Update the main.py

Notes:

In `datascience` > `utils` > `commpon.py`:
``from box import ConfigBox``

Used for accessing dicts key-values  
- which can usually be accessed by dict['key1']
- Allows dict.key1

``from ensure import EnsureAnnotations``
