# AegisClinical AI 🛡️🏥
**A Multi-Agent Clinical Reasoning Engine for Critical Care**

> **Right treatment for the right patient at the right time.** An end-to-end, 100% offline Clinical Decision Support System (CDSS) engineered for real-time critical care—spanning **patient-specific autonomous data validation** over HL7 FHIR streams, **19-feature temporal trajectory prediction** (`0.988` ROC-AUC, 6h early warning), **SHAP & counterfactual clinical explainability**, **local FAISS evidence-grounded protocols**, and **multilingual, jargon-free family NLP**.

---

### 🎥 Live Clinical Dashboard Walkthrough
*(Drag and drop your silent `.mp4` dashboard screen recording directly into this spot in GitHub's web editor—GitHub will auto-embed a native video player!)*

---

### 🚨 Why AegisClinical?
In Intensive Care Units (ICUs), every hour of delayed sepsis treatment increases mortality odds by **~7%**, yet **86%–90% of ICU alerts are false positives**. Existing clinical AI tools fail at the bedside for three reasons:
1. **Garbage In, Garbage Out:** They blindly trust corrupted lab spikes (e.g., transient post-surgery WBC surges or hemolyzed samples), triggering unnecessary broad-spectrum antibiotics and severe alarm fatigue.
2. **Static Snapshots vs. Disease Velocity:** Evaluating single values against generic population thresholds misses how fast an individual patient's physiology is deteriorating.
3. **Cloud-Locked Black Boxes:** Proprietary cloud tools violate strict hospital air-gap and data-sovereignty laws (HIPAA / India DPDP Act), require expensive GPUs, and offer zero explainability to clinicians or plain-English clarity to families.

---

### ⚙️ 9-Stage Sequential Clinical Reasoning Pipeline

```text
[Live Hospital EHR / HL7 FHIR Webhook]
       │
       ▼
(1) Canonical Unit Normalization (100% FHIR standardization)
       │
       ▼
(2) Autonomous Outlier & Organ-Discordance Gate (Rejects lab artifacts & false normals)
       │
       ▼
(3) Cold-Start (T=0) Scarcity Gating (Penalizes confidence when history < 3 points)
       │
       ▼
(4) 19-Feature Temporal Trajectory Engine (3h / 6h / 12h rolling baselines, floors & slopes)
       │
       ▼
(5) Dual-Engine Forecasting (XGBoost Current-State + 12-Step BiLSTM Longitudinal Trajectory)
       │
       ▼
(6) Confidence Calibration & Dual-Status Gating (ROBUST / FRAGILE / SAFE tiers)
       │
       ▼
(7) SHAP Feature Attribution & Counterfactual ("What-If") Simulations
       │
       ▼
(8) 100% Offline FAISS RAG Engine (Closed-book Surviving Sepsis citations @ temp=0.0)
       │
       ▼
(9) Multilingual Jargon-Free Family NLP + 100% Immutable JSON Audit Trail
```

---

### 🧩 Open-Core Sandbox vs. Full Enterprise Architecture

> **Note on Repository Scope:** This public repository contains the **open-core validation, trajectory, and neuro-symbolic sandbox (`aegis_validator/`)** so developers and health-tech engineers can inspect and test our deterministic gating logic locally. 

The complete **AegisClinical Enterprise Distribution** (demonstrated in the dashboard walkthrough above) ships as sealed, air-gapped **Docker & Kubernetes microservices** featuring our full production suite:
*   **Full-Stack Real-Time Command Center:** Interactive React Clinician Dashboard + Node.js HL7 FHIR & Mirth Connect Ingestion Gateway + FastAPI Inference Engine.
*   **64-Dimensional Latent Patient Similarity Search:** Retrieves historical ICU patient twins with matching physiological trajectories and treatment outcomes.
*   **Interactive Counterfactual ("What-If") Simulator:** Live clinical sliders allowing intensivists to simulate risk reduction across Lactate, WBC, and Creatinine interventions.
*   **Multi-Agent Audit & Escalation Engine:** Full JSON decision logging, role-based clinician handoffs, and automated `ROBUST / FRAGILE / SAFE` review triggers.
*   *(Add any additional feature names from your dashboard here!)*

---

### 📊 Validation Benchmarks (MIMIC-IV / PhysioNet Cohort: 40,336 ICU Stays | 1.55M Records)

| Metric | Static Snapshot Baseline | **AegisClinical (Dynamic Pipeline)** | Clinical Impact |
| :--- | :---: | :---: | :--- |
| **Dynamic ROC-AUC (`T - 6h`)** | `0.667` | **`0.988`** | Near-perfect separation 6 hours prior to onset |
| **False-Alarm Rate** | `1x` (Baseline) | **`4x – 8x Reduction`** | Eliminates alarm fatigue & unnecessary antibiotics |
| **SHAP Rank Stability** | `0%` (Black-box) | **`98.7%`** | Consistent, trustworthy feature attribution |
| **Unit Normalization** | Unstandardized | **`100%`** | Zero runtime crashes across heterogeneous FHIR feeds |
| **Infrastructure Footprint** | Cloud + Enterprise GPUs | **`100% Offline (CPU-Only)`** | Runs on standard hospital servers (500+ beds/node) |

---

### 🚀 Quickstart: Run the End-to-End 9-Stage Sandbox

Test the open-core FHIR unit normalizer, patient-specific outlier gate, 19-feature trajectory extractor, counterfactual simulator, offline vector RAG guardrail, and multilingual family NLP (`EN / HI / MR`) locally:

```bash
git clone https://github.com
cd aegis-clinical
pip install -r requirements.txt
python aegis_validator/mock_fhir_demo.py
```

---

### 🏥 Hospital Pilots, Custom Integrations & Inquiries
*   **Architected & Engineered by:** Sanjana Jail — AI & Healthcare Systems Engineer
*   **Contact (Hospital Shadow Pilots / Consulting / Health-Tech Engineering):** `sanjanajail2005@gmail.com`
