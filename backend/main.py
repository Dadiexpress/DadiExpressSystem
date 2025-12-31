from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Iyi code irakenewe kugira ngo Vercel na Render bivugane
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Yemerera paji zose kuvugana na moteri
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Message": "Moteri ya DADIEXPRESS irakora!"}

