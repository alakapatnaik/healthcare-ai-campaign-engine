# 🏥 Healthcare AI: Content & Evaluation Engine
### **Enterprise-Grade AI Orchestration with Automated Quality Gates**



## 📋 Executive Summary
This project demonstrates a robust **Quality Engineering (QE) Framework** for Generative AI. In healthcare, "hallucinations" aren't just bugs—they are clinical risks. I built this engine to automate the generation of personalized patient outreach while maintaining a **Zero-Trust Audit Layer** that validates every output before delivery.

## 🏗️ Architectural Pillars
* **Data Integrity:** Synthetic population engine using `Faker` with strict deduplication to ensure HIPAA-safe, unique patient IDs.
* **Modular Orchestration:** Clean separation of concerns between Data Generation, Content Creation, and Clinical Auditing.
* **AI-as-a-Judge (The Auditor):** A secondary LLM agent (Llama-3.1) that critiques the generator for accuracy, tone, and clinical safety.
* **Business Intelligence Dashboard:** A dynamic KPI engine that calculates ROI and operational savings.



## 📊 Quality Engineering Dashboard (KPIs)
The system tracks mission-critical metrics to provide stakeholders with total transparency:

| Metric | Result | Status | Leader's Insight |
| :--- | :--- | :--- | :--- |
| **Medical Accuracy** | 100% | ✅ Green | Zero clinical errors detected in test batches. |
| **Hallucination Rate** | 0% | ✅ Green | Auditor successfully validated all medical claims. |
| **Avg Quality Score** | 4.1 / 5.0 | ✅ Green | High-pass; identifying personalization gaps for V2. |
| **Operational Savings**| $250.00 | ✅ Green | Calculated based on 10 emails vs. manual drafting. |



## 🛠️ Tech Stack
* **Engine:** Python 3.13
* **LLM Orchestration:** Groq Cloud (Llama-3.1-8b)
* **Data Science:** Pandas / NumPy
* **Validation:** Custom AI-as-a-Judge Logic

## 🚦 Quick Start
```bash
# 1. Setup Environment
pip install -r requirements.txt

# 2. Run Full Pipeline (Generate -> Send -> Audit)
python3 -m src.main

# 3. View Executive Dashboard
python3 -m src.dashboard
