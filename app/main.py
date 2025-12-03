from fastapi import FastAPI
from fastapi.responses import FileResponse 
from app.api.routes import router
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(
    title="Health Monitor Dashboard API",
    description="API for monitoring health metrics and detecting anomalies.",
    version="1.0.0",
)

# CORS (უსაფრთხოებისთვის, რომ HTML-მა იმუშაოს)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

# 👇 მთავარი გვერდი (UI)
@app.get("/")
def read_root():
    # ვეუბნები, რომ დააბრუნოს ჩემი index.html ფაილი
    file_path = os.path.join(os.getcwd(), "index.html")
    return FileResponse(file_path)