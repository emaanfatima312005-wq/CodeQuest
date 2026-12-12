
"""Load the trained CodeQuest models and predict challenge success."""

import json
from pathlib import Path

import joblib
import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = PROJECT_ROOT / "models" / "final"

RF_PATH = MODEL_DIR / "final_student_performance_model.joblib"
KMEANS_PATH = MODEL_DIR / "kmeans_student_profiler.joblib"
CONFIG_PATH = MODEL_DIR / "final_model_config.json"


class PerformancePredictor:
    def __init__(self):
        """Load the trained models and their configuration."""
        for path in (RF_PATH, KMEANS_PATH, CONFIG_PATH):
            if not path.exists():
                raise FileNotFoundError(f"Required model file not found: {path}")

        self.model = joblib.load(RF_PATH)
        self.kmeans = joblib.load(KMEANS_PATH)

        with open(CONFIG_PATH, "r", encoding="utf-8") as file:
            self.config = json.load(file)

        self.feature_columns = self.config["feature_columns"]
        self.cluster_features = self.config["cluster_features"]
        self.threshold = self.config["prediction_threshold"]

    def predict(self, features):
        """
        Predict the probability that a student will successfully
        complete a challenge.

        features must contain the 22 non-cluster features listed
        in final_model_config.json.
        """
        missing = [
            name for name in self.feature_columns
            if name != "cluster_id" and name not in features
        ]

        if missing:
            raise ValueError(
                "Missing required model features: " + ", ".join(missing)
            )

        row = dict(features)

        # Assign cluster membership only when history exists.
        has_history = int(row["has_history"]) == 1

        if has_history:
            cluster_input = pd.DataFrame(
                [[row[name] for name in self.cluster_features]],
                columns=self.cluster_features
            )
            cluster_number = int(self.kmeans.predict(cluster_input)[0])
            row["cluster_id"] = str(cluster_number)
        else:
            row["cluster_id"] = self.config["cold_start_cluster_id"]

        # Match the exact feature order used during training.
        input_df = pd.DataFrame(
            [[row[name] for name in self.feature_columns]],
            columns=self.feature_columns
        )

        probability = float(self.model.predict_proba(input_df)[0][1])
        prediction = int(probability >= self.threshold)

        return {
            "prediction": prediction,
            "label": (
                "Successful" if prediction == 1 else "Unsuccessful"
            ),
            "success_probability": probability,
            "cluster_id": row["cluster_id"],
            "threshold": self.threshold,
        }


# Convenient function for the rest of the application.
_predictor = None


def get_predictor():
    global _predictor
    if _predictor is None:
        _predictor = PerformancePredictor()
    return _predictor


def predict_challenge_success(features):
    return get_predictor().predict(features)
