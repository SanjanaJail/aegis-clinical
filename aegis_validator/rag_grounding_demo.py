""" Stage 8: Closed-book vector retrieval + citation guardrail """
import numpy as np
from typing import Dict, List
class OfflineGuidelineRAGDemo:
  """
    It demonstrates AegisClinical's closed-book offline RAG guardrail:
    - Vector similarity retrieval over local clinical protocol chunks
    - Strict similarity threshold refusal (zero hallucination fallback)
    - Mandatory inline source citations over locked deterministic states
    """

  KNOWLEDGE_BASE = [
      {
          "id": "SSC-2021-1.2",
          "topic": "lactate hypoperfusion shock resuscitation",
          "embedding": np.array([0.92, 0.85, 0.15, 0.78]),
          "source": (
              "Surviving Sepsis Campaign International Guidelines (Sec. 1.2)"
          ),
          "text": (
              "Elevated serum lactate (>2.0 mmol/L) with upward trajectory"
              " signals tissue hypoperfusion. Re-measure lactate within 2-4"
              " hours and evaluate hemodynamic responsiveness."
          ),
      },
      {
          "id": "CC-STRESS-04",
          "topic": "postoperative transient wbc spike benign stress",
          "embedding": np.array([0.12, 0.18, 0.94, 0.25]),
          "source": (
              "Critical Care Biomarker Consensus (Post-Op Leukocytosis vs."
              " Sepsis)"
          ),
          "text": (
              "Isolated WBC elevation with plateauing 3h slope and normal"
              " lactate (<2.0 mmol/L) reflects physiological surgical stress;"
              " observe longitudinal trend prior to antimicrobial escalation."
          ),
      },
      {
          "id": "KDIGO-AKI-2.1",
          "topic": "creatinine acute kidney injury renal trajectory",
          "embedding": np.array([0.45, 0.30, 0.20, 0.95]),
          "source": "KDIGO Clinical Practice Guideline for Acute Kidney Injury",
          "text": (
              "Rapid >=50% relative increase in serum creatinine over baseline"
              " indicates acute renal dysfunction; review nephrotoxic agents"
              " and fluid balance."
          ),
      },
  ]

  @staticmethod
  def _cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    return float(
        np.dot(a, b) / ((np.linalg.norm(a) * np.linalg.norm(b)) + 1e-8)
    )

  @classmethod
  def retrieve_grounded_protocol(
      cls, query_vector: List[float], min_threshold: float = 0.75
  ) -> Dict[str, str]:
    q_vec = np.array(query_vector, dtype=float)
    best_chunk = None
    best_score = -1.0

    for chunk in cls.KNOWLEDGE_BASE:
      score = cls._cosine_similarity(q_vec, chunk["embedding"])
      if score > best_score:
        best_score = score
        best_chunk = chunk

    # Anti-hallucination guardrail: refuse to generate if similarity is too low
    if best_chunk is None or best_score < min_threshold:
      return {
          "status": "REFUSED_LOW_SIMILARITY",
          "similarity": f"{best_score:.3f}",
          "guidance": (
              "Insufficient guideline match in local index. Deferring to"
              " attending intensivist."
          ),
          "citation": "N/A",
      }

    return {
        "status": "GROUNDED_OK",
        "similarity": f"{best_score:.3f}",
        "guidance": best_chunk["text"],
        "citation": f"[{best_chunk['id']}] {best_chunk['source']}",
    }
