import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# 1. გარემოს გამართვა
current_file = Path(__file__).resolve()
project_root = current_file.parent.parent.parent
env_path = project_root / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

#  დაემატა language პარამეტრი
def get_llm_summary(summary_report: str, language: str) -> str:
    if not api_key:
        return "⚠️ API Key missing. Check .env file."

    # სისტემური ინსტრუქცია ენის მიხედვით
    system_instruction = f"You are a senior health data analyst. You MUST answer in {language} language only."

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system", 
                    "content": system_instruction # <-- აქ ვაწვდი ენის ინსტრუქციას
                },
                {
                    "role": "user", 
                    "content": summary_report # <-- აქ მხოლოდ მონაცემები მიდის, ზედმეტი ინგლისური ტექსტის გარეშე
                }
            ],
            max_tokens=350 # ცოტა გავზარდე, რომ ქართულად აზრის გაშლა მოასწროს
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ AI Error: {str(e)}"