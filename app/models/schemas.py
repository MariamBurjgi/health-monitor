from pydantic import BaseModel
from typing import List, Optional

class HealthData(BaseModel):
    timestamp: str
    steps: int
    heart_rate: int

class HealthSummary(BaseModel):
    average_heart_rate: float
    maximum_heart_rate: int
    anomaly_detected: bool
    anomaly_time: Optional[str]
    summary_report: Optional[str] # This will be filled by the LLM later

class HealthDataList(BaseModel):
    data: List[HealthData]
