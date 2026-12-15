 """ Stage 1: 100%  FHIR unit normalization"""
class CanonicalUnitNormalizer:
    """This is to enforce 100% canonical unit standardization across heterogeneous HL7 FHIR Observation streams."""

    CONVERSION_RULES = {
        "wbc": {
            "10*3/ul": 1.0,
            "10^3/ul": 1.0,
            "k/ul": 1.0,
            "cells/ul": 0.001,
            "10*9/l": 1.0,
        },
        "lactate": {
            "mmol/l": 1.0,
            "mg/dl": 0.111,  
        },
        "creatinine": {
            "mg/dl": 1.0,
            "umol/l": 0.0113,  
        },
    }

    @classmethod
    def normalize(cls, biomarker: str, value: float, unit: str) -> float:
        key = biomarker.strip().lower()
        u = unit.strip().lower()
        if key not in cls.CONVERSION_RULES:
            raise ValueError(f"Unsupported biomarker: {biomarker}")
        if u not in cls.CONVERSION_RULES[key]:
            raise ValueError(f"Unrecognized unit '{unit}' for {biomarker}")
        return round(float(value) * cls.CONVERSION_RULES[key][u], 4)
