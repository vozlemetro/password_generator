from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/generator_password/{base_word}")
async def generator_password(base_word):
    symbols = "!@#$%&*"
    r1 = random.choice(symbols)
    base_word = base_word.capitalize()
    r2 = r1 + base_word
    r3 = random.randint(1,9)
    secure_password = str(r3) + r2
    return {'result':secure_password}