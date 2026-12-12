from src.performance_predictor import get_predictor

predictor = get_predictor()

print("Random Forest loaded:", predictor.model is not None)
print("K-Means loaded:", predictor.kmeans is not None)
print("Expected input features:", len(predictor.feature_columns))
print("Cluster features:", predictor.cluster_features)

print("\nAI model integration module loaded successfully!")