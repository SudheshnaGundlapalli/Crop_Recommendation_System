from fastapi import FastAPI
import pickle

app = FastAPI()

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

@app.get("/")
def home():
    return {"message": "Crop Recommendation API is running"}