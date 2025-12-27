from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import routing

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "SmartCommute Backend Running"}

# IMPORTANT: This loads routing.py endpoints properly
app.include_router(routing.router, prefix="/routing", tags=["Routing"])
