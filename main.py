# import uvicorn

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime



app = FastAPI(
    title="AstroTell Prototype",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://studio9753.wordpress.com/", "127.0.0.1:8000" ,"https://studio9753.wordpress.com"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def sun_sign_from_date(d):
    m, day = d.month, d.day
    if (m == 1 and day >= 20) or (m == 2 and day <= 18):
        return "Aquarius"
    if (m == 2 and day >= 19) or (m == 3 and day <= 20):
        return "Pisces"
    if (m == 3 and day >= 21) or (m == 4 and day <= 19):
        return "Aries"
    if (m == 4 and day >= 20) or (m == 5 and day <= 20):
        return "Taurus"
    if (m == 5 and day >= 21) or (m == 6 and day <= 20):
        return "Gemini"
    if (m == 6 and day >= 21) or (m == 7 and day <= 22):
        return "Cancer"
    if (m == 7 and day >= 23) or (m == 8 and day <= 22):
        return "Leo"
    if (m == 8 and day >= 23) or (m == 9 and day <= 22):
        return "Virgo"
    if (m == 9 and day >= 23) or (m == 10 and day <= 22):
        return "Libra"
    if (m == 10 and day >= 23) or (m == 11 and day <= 21):
        return "Scorpio"
    if (m == 11 and day >= 22) or (m == 12 and day <= 21):
        return "Sagittarius"

    return "Capricorn"

@app.get("/api/prediction")
def prediction(dob: str):
    """
    Query param: dob=YYYY-MM-DD
    Returns: { dob, sun_sign, prediction }
    """
    try:
        dt = datetime.fromisoformat(dob).date()
    except Exception:
        raise HTTPException(status_code=400, detail="dob must be YYYY-MM-DD")
    sign = sun_sign_from_date(dt)
    prediction_text = f"{sign}: A favorable day for creative work and new decisions."
    return {"dob": dob, "sun_sign": sign, "prediction": prediction_text}




# if __name__ == "__main__":
#     uvicorn.run(app, host='localhost', port=8000)