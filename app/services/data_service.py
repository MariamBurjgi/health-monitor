import pandas as pd
import random
from datetime import datetime, timedelta

def generate_health_data():
    data = []
    now = datetime.now()
    
    for i in range(24):
        timestamp = now - timedelta(hours=i)
        hour = timestamp.hour
        
        steps = 0
        heart_rate = 0
        
        if 8 <= hour < 23:  # Day time
            steps = random.randint(500, 2000)
            heart_rate = random.randint(80, 110)
        else:  # Night time
            steps = random.randint(0, 50) # ~0 steps
            heart_rate = random.randint(50, 65)
            
        # Hardcoded anomaly at 03:00 AM
        if hour == 3:
            steps = 0
            heart_rate = 145
            
        data.append({
            "timestamp": timestamp.isoformat(),
            "steps": steps,
            "heart_rate": heart_rate
        })
    
    return data[::-1] # Reverse to have data from oldest to newest
