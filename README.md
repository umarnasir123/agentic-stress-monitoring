<div align="center">

# 🫀 Agentic Stress Monitoring System

**Can a wearable watch tell when you are stressed — and can AI agents explain why?**

A multi-agent Agentic AI system that monitors stress from wearable signals, built step by step as my BS AI final year project at Bacha Khan University Charsadda.

[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)](https://scikit-learn.org)
[![Colab](https://img.shields.io/badge/Google-Colab-yellow)](https://colab.research.google.com)

</div>

---

## 📖 The Story

My supervisor gave me a research paper from the University of Galway, Ireland — *Agentic AI System for Stress Monitoring: A Multi-agent Healthcare Crew* (Iqbal, Curry & Ullah, 2026). The paper used heart rate and breathing rate from an Empatica E4 watch, with two AI agents, and reported **97% accuracy**.

I rebuilt the whole system myself to understand it properly. That is where things got interesting.

## 🔍 What I Found

When I included the **time column** as a feature, I got **97.77%** — almost exactly the paper's number. When I removed it, accuracy dropped to **74.27%**. The stress tasks in the experiment happen at fixed times, so the model was learning the schedule, not the body. This is called **data leakage**, and finding it became the heart of my project.

So I evaluated honestly: **participant-wise Group K-Fold**, where the model is tested on people it has never seen. Then I went further than the paper — the dataset also contains **EDA (skin conductance), skin temperature and HRV** signals that the paper never used. I added them, tuned the model, balanced the classes, and compared everything fairly.

## 📊 Results

| Model | Accuracy | F1 |
|---|---|---|
| Base Paper Random Forest | 97.00% | — |
| Base Paper AdaBoost | 82.00% | — |
| Our RF (HR + RR only) | 65.59% | 0.2992 |
| Our RF (+ EDA + TEMP + HRV) | 66.23% | 0.2892 |
| **Our Tuned Multimodal RF** | **65.06%** | **0.4287** |
| Our Soft Voting Ensemble | 63.79% | 0.3616 |

The honest numbers are lower than 97%, but they are real. F1 — how well the model actually catches stressed people — improved from **0.29 to 0.43** through multimodal signals, class balancing and tuning.

## 🤖 The Four Agents

**Model Agent** reads the wearable signals and estimates stress probability. **Supervisor Agent** watches the personalised threshold — if your heart rate rises 15 bpm above your own baseline, it acts even if the model is unsure. **Clinical Summary Agent** writes the patient report with recommendations. **Memory Agent** remembers your baseline across sessions, so the system adapts to you personally. Every decision is recorded in an **audit trace**, so anyone can see exactly why a report was generated.

## 🧪 Methodology

Dataset handling and preprocessing, 60-second window features, personalised baseline features, Group K-Fold validation, hyperparameter tuning with RandomizedSearchCV, ensemble comparison, and full metrics — Accuracy, F1, Precision, Recall and AUC-ROC. Nine models compared in total, best model recommended honestly even when the ensemble did not win.

## 🖥️ Patient System

A patient enters simple values — name, age, PSS score, resting and current heart rate, breathing rate — with normal ranges shown under each input. The agents work behind the scenes and return a stress result with a downloadable pathology-style PDF report.

---

*Research system only — not a medical diagnosis. Built with Python, scikit-learn, Gradio and ReportLab. Dataset: Stress-Predict (35 participants, Empatica E4).*
