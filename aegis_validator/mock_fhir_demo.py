import pandas as pd
from unit_normalizer import CanonicalUnitNormalizer
from outlier_gate import PatientOutlierGate
from temporal_features import TemporalTrajectoryEngine

def run_demo():
    print("=== AegisClinical: Offline HL7 FHIR Telemetry Validation Demo ===\n")

    # Scenario 1: Benign post-op WBC spike (floor remains low, lactate stable)
    post_op_wbc = pd.Series([8.2, 8.5, 8.4, 8.6, 8.5, 16.2, 15.8, 15.5])
    norm_wbc = CanonicalUnitNormalizer.normalize("wbc", 15500, "cells/uL")
    valid, status, conf = PatientOutlierGate.validate_observation("wbc", norm_wbc, post_op_wbc.tolist()[:-1])
    traj = TemporalTrajectoryEngine.extract_biomarker_trajectory(post_op_wbc)

    print(f"[Scenario 1: Post-Op Stress Spike]")
    print(f"Normalized WBC: {norm_wbc} x10^3/uL | Gate: {status} | Confidence: {conf}")
    print(f"Trajectory -> 3h Slope: {traj['slope_3h']}, 6h Min Floor: {traj['rolling_min_6h']}\n")

    # Scenario 2: False-normal WBC contradicted by Lactate & Creatinine crash
    discordance = PatientOutlierGate.check_organ_discordance(wbc=8.4, lactate=4.6, creatinine=2.8)
    print(f"[Scenario 2: Multivariate Organ Cross-Check]")
    print(f"Result: {discordance}\n")

if __name__ == "__main__":
    run_demo()
