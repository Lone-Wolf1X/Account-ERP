from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Nepal Anti-Fraud ERP API",
    description="Backend engine for the ERP ecosystem focusing on high concurrency and strict audit compliance.",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Nepal Anti-Fraud ERP API. System is Operational."}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
