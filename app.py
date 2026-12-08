
from flask import Flask, render_template, request
import os
import sys
import subprocess
import logging
import numpy as np
from src.datascience.pipeline.prediction_pipeline import PredictionPipeline


# Initialize Flask application
app = Flask(__name__)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@app.route('/', methods=['GET'])
def homePage():
    """Display the home page."""
    return render_template("index.html")


@app.route('/train', methods=['GET'])
def training():
    """Execute the ML training pipeline."""
    try:
        result = subprocess.run(
            [sys.executable, "main.py"],
            capture_output=True,
            text=True,
            check=True
        )

        logger.info("Training completed successfully.")
        return "Training Successful!"

    except subprocess.CalledProcessError as e:
        logger.error("Training failed: %s", e.stderr)
        return "Training Failed. Please check the application logs.", 500

    except Exception as e:
        logger.exception("Unexpected error during training: %s", e)
        return "An error occurred during training.", 500


@app.route('/predict', methods=['POST', 'GET'])
def index():
    """Accept user inputs and return ML model predictions."""

    if request.method == 'POST':
        try:
            # Read and convert user inputs
            fixed_acidity = float(request.form['fixed_acidity'])
            volatile_acidity = float(request.form['volatile_acidity'])
            citric_acid = float(request.form['citric_acid'])
            residual_sugar = float(request.form['residual_sugar'])
            chlorides = float(request.form['chlorides'])
            free_sulfur_dioxide = float(request.form['free_sulfur_dioxide'])
            total_sulfur_dioxide = float(request.form['total_sulfur_dioxide'])
            density = float(request.form['density'])
            pH = float(request.form['pH'])
            sulphates = float(request.form['sulphates'])
            alcohol = float(request.form['alcohol'])

            # Prepare input data
            data = [
                fixed_acidity,
                volatile_acidity,
                citric_acid,
                residual_sugar,
                chlorides,
                free_sulfur_dioxide,
                total_sulfur_dioxide,
                density,
                pH,
                sulphates,
                alcohol
            ]

            # Convert to NumPy array
            data = np.array(data, dtype=float).reshape(1, 11)

            # Validate input values
            if not np.isfinite(data).all():
                return "Invalid input: Please enter valid finite numerical values.", 400

            # Initialize prediction pipeline
            obj = PredictionPipeline()

            # Generate prediction
            predict = obj.predict(data)

            logger.info("Prediction generated successfully.")

            # Display prediction
            return render_template(
                'results.html',
                prediction=str(predict)
            )

        except ValueError as e:
            logger.warning("Invalid input provided: %s", e)
            return "Invalid input: Please enter valid numerical values.", 400

        except KeyError as e:
            logger.warning("Missing input field: %s", e)
            return "Missing required input fields.", 400

        except Exception as e:
            logger.exception("Prediction failed: %s", e)
            return "Something went wrong while generating the prediction.", 500

    else:
        return render_template("index.html")


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False
    )
