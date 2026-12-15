""" Stage 4: Backward-looking trajectory engine"""
import numpy as np
import pandas as pd
from typing import Dict

class TemporalTrajectoryEngine:
    """
    It is for extracting leak-free backward-looking 3h, 6h, and 12h rolling baselines,
    volatility bounds and first-derivative velocity slopes.
    """

    WINDOWS = [3, 6, 12]

    @classmethod
    def extract_biomarker_trajectory(cls, series: pd.Series) -> Dict[str, float]:
        features = {"current": float(series.iloc[-1])}

        for w in cls.WINDOWS:
            window_slice = series.iloc[-w:] if len(series) >= w else series
            features[f"rolling_mean_{w}h"] = float(window_slice.mean())
            features[f"rolling_max_{w}h"] = float(window_slice.max())
            features[f"rolling_min_{w}h"] = float(window_slice.min())

            if len(window_slice) >= 2:
                x = np.arange(len(window_slice))
                slope = np.polyfit(x, window_slice.values, 1)[0]
                pct_change = (window_slice.iloc[-1] - window_slice.iloc[0]) / (abs(window_slice.iloc[0]) + 1e-6)
            else:
                slope = 0.0
                pct_change = 0.0

            features[f"slope_{w}h"] = round(float(slope), 4)
            features[f"pct_change_{w}h"] = round(float(pct_change), 4)

        features["trend_direction"] = (
            1 if features["slope_3h"] > 0.05 else (-1 if features["slope_3h"] < -0.05 else 0)
        )
        return features
