
import os
from pathlib import Path
import logging

# ---------------------------------------------------------
# LOGGING CONFIGURATION
# ---------------------------------------------------------
# Configures Python's logging module to display INFO-level
# messages and above.
#
# %(asctime)s -> Displays the current timestamp.
# %(message)s -> Displays the actual log message.
#
# Useful for tracking which directories and files are created.
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s]: %(message)s:'
)


# ---------------------------------------------------------
# PROJECT CONFIGURATION
# ---------------------------------------------------------

# Main project/package name.
# Using a variable makes it easier to rename the project
# without manually changing every folder path.
project_name = "datascience"


# ---------------------------------------------------------
# PROJECT DIRECTORY STRUCTURE
# ---------------------------------------------------------

# Contains all the directories and files required
# to initialize the Machine Learning project.
#
# Each path represents a file that should exist.
# Parent directories are automatically created if missing.

list_of_files = [

    # GitHub Actions workflow directory.
    # Used to define CI/CD pipelines, such as automated
    # testing, code quality checks and deployment.
    ".github/workflows/.gitkeep",

    # Main Python package.
    # __init__.py makes this directory a Python package.
    f"src/{project_name}/__init__.py",

    # Contains the core ML components.
    # Examples: data ingestion, data transformation,
    # model training, model evaluation and model prediction.
    f"src/{project_name}/components/__init__.py",

    # Contains reusable helper functions and utilities.
    # These are generic functionalities used across
    # multiple modules of the project.
    f"src/{project_name}/utils/__init__.py",

    # Contains common utility functions.
    # Examples: reading YAML files, saving models,
    # loading datasets, creating directories, etc.
    f"src/{project_name}/utils/common.py",

    # Contains configuration-related modules.
    # Responsible for reading configuration files and
    # providing configuration objects to other modules.
    f"src/{project_name}/config/__init__.py",

    # Contains configuration manager/classes.
    # Connects YAML configuration values with Python code.
    f"src/{project_name}/config/configuration.py",

    # Contains ML pipeline-related modules.
    # Defines the sequence of operations involved in
    # training or predicting with the ML model.
    f"src/{project_name}/pipeline/__init__.py",

    # Contains entity classes and structured data objects.
    # Used to define the structure of configuration objects,
    # artifacts and other project-related data.
    f"src/{project_name}/entity/__init__.py",

    # Contains configuration entity/dataclass definitions.
    # Examples: DataIngestionConfig, ModelTrainingConfig,
    # ModelEvaluationConfig, etc.
    f"src/{project_name}/entity/config_entity.py",

    # Contains project-wide constants.
    # Examples: directory names, file names, configuration
    # keys, model filenames and default values.
    f"src/{project_name}/constants/__init__.py",

    # -----------------------------------------------------
    # EXTERNAL CONFIGURATION FILES
    # -----------------------------------------------------

    # Main configuration file.
    # Stores paths, data sources, artifact directories,
    # model settings and other project configurations.
    "config/config.yaml",

    # Stores ML experiment parameters.
    # Examples: learning rate, batch size, epochs,
    # random state, model hyperparameters, etc.
    "params.yaml",

    # Stores the expected structure/schema of the dataset.
    # Examples: column names, data types and validation rules.
    "schema.yaml",

    # Main entry point for executing the project.
    # Can be used to trigger the training pipeline.
    "main.py",

    # Defines instructions for building a Docker image.
    # Specifies the base image, dependencies, working
    # directory and application startup command.
    "Dockerfile",

    # Python package configuration file.
    # Defines package metadata and dependencies.
    # Allows the project to be installed using pip.
    "setup.py",

    # Jupyter notebook for initial research and experimentation.
    # Used for EDA, visualization, feature engineering,
    # testing algorithms and prototyping.
    "research/research.ipynb",

    # Contains HTML templates for the web interface.
    # Commonly used with Flask or FastAPI template engines.
    "templates/index.html",
    "requirements.txt",
    ".gitignore",
    # Application entry point for the frontend/web interface.
    # Could contain a Streamlit, Flask or other application.
    "app.py"
]


# ---------------------------------------------------------
# AUTOMATIC FILE AND DIRECTORY GENERATION
# ---------------------------------------------------------

# Iterate through every file path specified above.
for filepath in list_of_files:

    # Convert the string path into a Path object.
    # pathlib provides convenient cross-platform path handling.
    filepath = Path(filepath)

    # Split the complete path into:
    # filedir  -> Parent directory
    # filename -> Actual file name
    
    # Example:
    # filepath = src/datascience/utils/common.py
    # filedir  = src/datascience/utils
    # filename = common.py
    filedir, filename = os.path.split(filepath)

    # Check whether a parent directory exists in the path.
    if filedir != "":

        # Create the directory and any missing parent directories.
        #
        # exist_ok=True prevents an error if the directory
        # already exists.
        os.makedirs(filedir, exist_ok=True)

        # Log the directory creation/verification.
        logging.info(
            f"Creating directory {filedir} for the file: {filename}"
        )

    # Check whether the file does not exist OR is empty.
    #
    # os.path.exists(filepath) -> Checks file existence.
    # os.path.getsize(filepath) -> Returns file size in bytes.
    #
    # A zero-byte file is considered empty.
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):

        # Open the file in write mode.
        # If it doesn't exist, Python creates it.
        # If it exists but is empty, it remains empty.
        with open(filepath, "w") as f:

            # pass is a placeholder statement.
            # It performs no operation.
            # Here, we simply want to create an empty file.
            pass

            # Log the file creation.
            logging.info(f"Creating empty file: {filepath}")

    else:

        # If the file already exists and contains data,
        # do not overwrite it.
        # This protects existing project code and content.
        logging.info(f"{filename} already exists")
