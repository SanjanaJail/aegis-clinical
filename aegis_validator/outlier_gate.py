""" Stage 2 & 3: Patient-specific Z score, floor & T=0 gating"""
import numpy as np
from typing import Dict, List, Tuple

class PatientOutlierGate:
    """
    Deterministic physiological hard-bounds + patient-specific rolling Z-score
    and multi-organ discordance filter.
    """

    HARD_BOUNDS = {
        "wbc": (0.1, 400.0),        # x10^3/uL
        "lactate": (0.1, 35.0),     # mmol/L
        "creatinine": (0.1, 25.0),  # mg/dL
    }

    @classmethod
    def validate_observation(
        cls, biomarker: str, value: float, history: List[float]
    ) -> Tuple[bool, str, float]:
        key = biomarker.lower()
        low, high = cls.HARD_BOUNDS[key]

        # Gate 1: Physiological hard-bounds
        if value is None or np.isnan(value) or value < low or value > high:
            return False, f"REJECTED_ARTIFACT: {biomarker}={value} outside biological bounds [{low}, {high}]", 0.0

        # Gate 2: Cold-Start (T=0) scarcity gating
        if len(history) < 3:
            return True, "COLD_START_LOW_CONFIDENCE: Insufficient longitudinal history (<3 points)", 0.25

        # Gate 3: Patient-specific rolling Z-score check
        mean = float(np.mean(history[-12:]))
        std = float(np.std(history[-12:])) + 1e-6
        z_score = abs((value - mean) / std)

        if z_score > 3.5:
            return True, f"TRANSIENT_SPIKE_FLAGGED: Personalized Z-score={z_score:.2f} (verify trajectory floor)", 0.65

        return True, "VALIDATED_NOMINAL", 0.95

    @staticmethod
    def check_organ_discordance(wbc: float, lactate: float, creatinine: float) -> str:
        """Detects severe multi-organ contradiction (e.g., false-normal WBC during perfusion/renal crash)."""
        if (7.0 <= wbc <= 11.0) and (lactate > 3.5 and creatinine > 2.2):
            return "HIGH_UNCERTAINTY_DISCORDANCE: Normal WBC contradicts elevated Lactate/Creatinine — verify lab draw."
        return "COHERENT"
