# 💓 Health Monitor AI Dashboard

A smart backend service that monitors user health metrics (Heart Rate & Steps) and uses an LLM (OpenAI) to detect anomalies and provide medical insights.

## 🚀 Features
- **Time-series Data API:** Serves hourly health metrics.
- **Anomaly Detection:** Automatically detects mismatch between physical activity (Steps) and Heart Rate.
- **AI Analyst:** Uses GPT-4o-mini to explain trends in plain English (Supports 🇺🇸 English & 🇬🇪 Georgian).
- **Dashboard:** A simple UI to visualize data and interact with the AI.

## 🛠 Tech Stack
- **Language:** Python 3.10+
- **Framework:** FastAPI
- **Data Processing:** Pandas
- **AI:** OpenAI API
- **Frontend:** HTML/Chart.js (Simple Dashboard)

## 🏃‍♂️ How to Run

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd health-monitor
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup Environment
Create a `.env` file in the root directory and add your OpenAI Key:
```env
OPENAI_API_KEY=sk-your-key-here
```

### 4. Run the Server
```bash
uvicorn app.main:app --reload
```

### 5. Open Dashboard
Visit: `http://127.0.0.1:8000/`

## 🧠 LLM Strategy (The "Why")
Instead of feeding raw time-series data (which is token-expensive) to the LLM, I implemented a **Hybrid Approach**:
1. **Pandas Pre-processing:** The system first calculates statistics (Avg, Max) and detects anomalies programmatically (Rule-based: Steps < 10 & HR > 120).
2. **Context Injection:** Only the summarized "Facts" and the anomaly context are sent to the LLM.
3. **Prompt Engineering:** The System Prompt instructs the AI to act as a "Senior Health Analyst" and allows dynamic language switching.

This ensures the system is **fast, cheap, and scalable** even with millions of rows.