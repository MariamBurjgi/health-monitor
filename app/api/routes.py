from fastapi import APIRouter
import pandas as pd
from app.services.data_service import generate_health_data
from app.services.llm_service import get_llm_summary

router = APIRouter()

@router.get("/metrics")
def get_metrics():
    return {"data": generate_health_data()}

@router.post("/analyze")
def analyze_data(language: str = "english"):
    
    # 1. მონაცემები
    raw_data = generate_health_data()
    df = pd.DataFrame(raw_data)
    
    # 2. სტატისტიკა
    avg_hr = int(df["heart_rate"].mean())
    max_hr = int(df["heart_rate"].max())
    
    # ანომალია
    anomaly = df[(df["steps"] < 10) & (df["heart_rate"] > 120)]
    anomaly_detected = not anomaly.empty
    anomaly_time = str(anomaly.iloc[0]["timestamp"]) if anomaly_detected else "None"
    
    # 3. ტექსტი AI-სთვის (მხოლოდ ფაქტები)
    facts_for_ai = f"""
    Analyze these health metrics and provide a diagnosis:
    
    - Average Heart Rate: {avg_hr} bpm
    - Max Heart Rate: {max_hr} bpm
    - Anomaly Detected: {anomaly_detected}
    - Anomaly Time: {anomaly_time}
    - Context: At the anomaly time, user steps were 0 (resting), but heart rate was high.
    
    Output Format:
    1. Overall Trend
    2. Anomaly Explanation
    3. Potential Causes
    4. Recommendation
    """

    # 4. გაგზავნა AI-სთან (ენის მითითებით!)
    # 👇 აქ გადავცემთ მეორე პარამეტრად language-ს
    ai_response = get_llm_summary(facts_for_ai, language)

    return {
        "requested_language": language,
        "statistics": {
            "average_heart_rate": avg_hr,
            "maximum_heart_rate": max_hr,
            "anomaly_detected": anomaly_detected
        },
        "ai_analysis": ai_response
    }