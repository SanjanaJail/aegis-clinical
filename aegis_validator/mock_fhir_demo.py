import pandas as pd
from outlier_gate import PatientOutlierGate
from reasoning_pipeline_demo import NeuroSymbolicReasoningSandbox
from temporal_features import TemporalTrajectoryEngine
from unit_normalizer import CanonicalUnitNormalizer


def run_demo():
  print(
      "=== AegisClinical: End-to-End Neuro-Symbolic Clinical Reasoning"
      " Sandbox ===\n"
  )

  # 1. Patient-Specific Trajectory & Outlier Validation (Post-Op WBC Spike vs. True Sepsis)
  post_op_wbc = pd.Series([8.2, 8.5, 8.4, 8.6, 8.5, 16.2, 15.8, 15.5])
  norm_wbc = CanonicalUnitNormalizer.normalize("wbc", 15500, "cells/uL")
  valid, gate_status, conf = PatientOutlierGate.validate_observation(
      "wbc", norm_wbc, post_op_wbc.tolist()[:-1]
  )
  wbc_traj = TemporalTrajectoryEngine.extract_biomarker_trajectory(post_op_wbc)

  print("[1] Autonomous Patient-Specific Validation & Trajectory")
  print(
      f"    Normalized WBC: {norm_wbc} x10^3/uL | Gate: {gate_status} |"
      f" Confidence: {conf}"
  )
  print(
      f"    3h Slope: {wbc_traj['slope_3h']} | 6h Min Floor:"
      f" {wbc_traj['rolling_min_6h']} (Floor anchored -> benign spike)\n"
  )

  # 2. Dual-Engine Fusion (Current-State vs. Temporal Trajectory)
  fusion = NeuroSymbolicReasoningSandbox.dual_engine_fusion(
      current_risk=0.78, temporal_risk=0.22
  )
  print("[2] Dual-Engine Risk Fusion")
  print(
      f"    Status: {fusion['dual_status']} | Fused Score:"
      f" {fusion['fused_risk']} | Tier: {fusion['confidence_tier']}\n"
  )

  # 3. Counterfactual XAI & Closed-Book Guideline Grounding
  what_if = NeuroSymbolicReasoningSandbox.simulate_counterfactual(
      {"current_lactate": 3.4}, target_lactate=1.6
  )
  guidance = NeuroSymbolicReasoningSandbox.generate_grounded_guidance(
      fusion["dual_status"], lactate=1.4
  )
  print("[3] Counterfactual XAI & Offline Guideline Grounding")
  print(f"    {what_if}")
  print(f"    Guidance: {guidance['recommendation']}")
  print(f"    Source Citation: [{guidance['citation']}]\n")


if __name__ == "__main__":
  run_demo()
