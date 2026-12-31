import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin

class NetworkFeatureEngineer(BaseEstimator, TransformerMixin):

    def fit(self, X, y=None):
        required = ["spkts", "dpkts", "sbytes", "dbytes"]

        missing = [c for c in required if c not in X.columns]

        if missing:
            raise ValueError(
                f"Missing feature-engineering inputs: {missing}"
            )

        return self

    def transform(self, X):
        result = X.copy()

        result["total_packets"] = (
            result["spkts"] + result["dpkts"]
        )

        result["total_bytes"] = (
            result["sbytes"] + result["dbytes"]
        )

        denominator = result["total_bytes"].replace(0, np.nan)

        result["source_byte_share"] = (
            result["sbytes"] / denominator
        ).fillna(0)

        return result