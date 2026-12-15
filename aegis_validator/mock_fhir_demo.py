""" Full end to end 9 stages CLI demonstration """
from multilingual_family_nlp_demo import MultilingualFamilyNLPDemo
from outlier_gate import PatientOutlierGate
import pandas as pd
from rag_grounding_demo import OfflineGuidelineRAGDemo
from reasoning_pipeline_demo import NeuroSymbolicReasoningSandbox
from temporal_features import TemporalTrajectoryEngine
from unit_normalizer import CanonicalUnitNormalizer


def run_full_pipeline_demo():
  print(
      "=========================================================================="
  )
  print(
      "  AegisClinical: End-to-End 9-Stage Neuro-Symbolic Clinical Reasoning"
      " Demo"
  )
  print(
      "==========================================================================\n"
  )

  # STAGE 1: Canonical HL7 FHIR Unit Normalization
  raw_wbc_cells = 15500  # Arriving in cells/uL instead of canonical 10^3/uL
  norm_wbc = CanonicalUnitNormalizer.normalize("wbc", raw_wbc_cells, "cells/uL")
  print(f"[Stage 1: FHIR Normalization]")
  print(
      f"  Raw FHIR WBC: {raw_wbc_cells} cells/uL  -->  Normalized: {norm_wbc}"
      " x10^3/uL\n"
  )

  # STAGE 2 & 3: Patient-Specific Outlier Gate & Cold-Start Scarcity Check
  patient_wbc_history = [8.2, 8.5, 8.4, 8.6, 8.5, 16.2, 15.8]
  is_valid, gate_status, gate_conf = PatientOutlierGate.validate_observation(
      "wbc", norm_wbc, patient_wbc_history
  )
  discordance = PatientOutlierGate.check_organ_discordance(
      wbc=norm_wbc, lactate=1.4, creatinine=0.9
  )
  print(f"[Stage 2 & 3: Autonomous Validation & Organ Coherence]")
  print(f"  Validation Gate : {gate_status} (Confidence: {gate_conf})")
  print(f"  Organ Check     : {discordance}\n")

  # STAGE 4: 19-Feature Temporal Trajectory Extraction (3h / 6h / 12h Windows)
  full_series = pd.Series(patient_wbc_history + [norm_wbc])
  traj = TemporalTrajectoryEngine.extract_biomarker_trajectory(full_series)
  print(f"[Stage 4: Temporal Trajectory Engineering]")
  print(
      f"  3h Slope: {traj['slope_3h']} | 6h Min Floor: {traj['rolling_min_6h']}"
      f" | Trend Direction: {traj['trend_direction']}"
  )
  print(
      "  (Diagnosis: Baseline floor remains anchored at 8.4 -> transient"
      " post-op spike, not sepsis)\n"
  )

  # STAGE 5 & 6: Dual-Engine Risk Fusion & Confidence Calibration
  fusion = NeuroSymbolicReasoningSandbox.dual_engine_fusion(
      current_risk=0.78, temporal_risk=0.22
  )
  print(f"[Stage 5 & 6: Dual-Engine Fusion & Calibration]")
  print(
      f"  Dual Status: {fusion['dual_status']} | Fused Score:"
      f" {fusion['fused_risk']} | Tier: {fusion['confidence_tier']}\n"
  )

  # STAGE 7: Counterfactual ("What-If") XAI Simulation
  what_if = NeuroSymbolicReasoningSandbox.simulate_counterfactual(
      {"current_lactate": 3.4}, target_lactate=1.6
  )
  print(f"[Stage 7: Counterfactual XAI Simulation]")
  print(f"  {what_if}\n")

  # STAGE 8: Closed-Book Offline Vector RAG Grounding
  # Query vector aligned with post-op transient WBC spike chunk
  rag_out = OfflineGuidelineRAGDemo.retrieve_grounded_protocol(
      [0.10, 0.20, 0.95, 0.22]
  )
  print(f"[Stage 8: Closed-Book Offline RAG Guardrail]")
  print(
      f"  Retrieval Status : {rag_out['status']} (Cosine Similarity:"
      f" {rag_out['similarity']})"
  )
  print(f"  Clinical Guidance: {rag_out['guidance']}")
  print(f"  Source Citation  : {rag_out['citation']}\n")

  # STAGE 9: Jargon-Free Multilingual Family Communication
  print(f"[Stage 9: Multilingual Jargon-Free Family NLP]")
  for lang_code in ["en", "hi", "mr", "ko", "de", "fr", "es", "zh"]:
    summary = MultilingualFamilyNLPDemo.generate_family_summary(
        fusion["dual_status"], lang_code
    )
    print(f"  [{summary['language']}] {summary['family_message']}")
  print(
      "\n=========================================================================="
  )


if __name__ == "__main__":
  run_full_pipeline_demo()
