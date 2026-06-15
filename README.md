# 🛡️ AI-Driven Zero Trust Next-Generation Firewall (AI-NGFW)

## 📌 Overview

AI-NGFW is a Machine Learning-powered Next Generation Firewall designed to provide real-time network traffic monitoring, anomaly detection, risk assessment, and automated threat mitigation.

---

## 🚀 Tech Stack

| Category | Technology |
|-----------|------------|
| 🐍 Language | Python |
| 📡 Packet Analysis | Scapy |
| 🤖 Machine Learning | Scikit-Learn (Isolation Forest) |
| 📊 Data Processing | Pandas, NumPy |
| 💾 Model Persistence | Joblib |
| 🌐 Networking | TCP/IP, UDP |
| 🔥 Firewall Engine | Windows Firewall / Rule Enforcement |
| 📁 Dataset | CICIDS2017 |
| 📝 Version Control | Git, GitHub |

---

## ⚡ Workflow

```text
🌐 Network Traffic
       │
       ▼
📡 Packet Capture (Scapy)
       │
       ▼
🔍 Packet Parsing
       │
       ▼
📊 Feature Extraction
       │
       ▼
🤖 Isolation Forest Model
       │
       ▼
🚨 Anomaly Detection
       │
       ▼
📈 Risk Score Calculation
       │
       ▼
🔥 Firewall Rule Engine
       │
 ┌─────┴─────┐
 ▼           ▼
✅ ALLOW   ❌ BLOCK
       │
       ▼
📝 Security Event Logging


PROJECT STRUCTURE
AI-NGFW/
│
├── 🤖 ai_engine/
├── 📡 packet_capture/
├── 🔥 firewall/
├── 📸 screenshots/
├── 💾 models/
├── 📝 logs/
│
├── 🚀 run.py
├── 📦 requirements.txt
└── 📖 README.md
