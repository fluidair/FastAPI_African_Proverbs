from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Proverb(BaseModel):
    proverb: str
    meaning: str
    details: str | None = None
    country: str | None = None

proverbs_db = [{"proverb":"The Baobab tree knows all secrets",
                "meaning":"You can never realy hide anything from mother nature",
                "details":"This proverb is from time immemorial",
                 "country":"Botswana"
                }]

@app.get("/")
def home_page():
    return {"message": "Welcome to African Proverbs API"}

@app.post("/proverbs")
def create_proverb(proverb: Proverb):
    new_id =  len(proverbs_db)+1
    entry = {"id": new_id,**proverb.model_dump(exclude_none=True)}
    proverbs_db.append(entry)
    return{"message": "Proverb added successfully", "data": entry}

@app.get("/proverbs")
def get_all_proverbs(proverb_id: int):
    return {"proverbs":proverbs_db[proverb_id]}