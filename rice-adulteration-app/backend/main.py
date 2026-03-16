import asyncio
import random
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow CORS so our React frontend can talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict")
async def predict_adulteration(image: UploadFile = File(...)):
    """
    Mock endpoint that simulates analyzing an uploaded rice image.
    Returns random but realistic-looking metrics after a short delay.
    """
    # Simulate processing time of the model
    await asyncio.sleep(2.5)
    
    # Generate some mock numbers to look realistic
    purity = random.randint(60, 96)
    adulteration = 100 - purity
    
    if adulteration <= 5:
        level = "LOW"
        compliance = "PASS"
        primary_adul = "None"
        pred = "Pure Basmati"
    elif adulteration <= 15:
        level = "MEDIUM"
        compliance = "FAIL"
        primary_adul = "Parmal"
        pred = "Slightly Mixed Samples"
    else:
        level = "HIGH"
        compliance = "FAIL"
        primary_adul = "IR-64 Non-Basmati"
        pred = "Highly Adulterated Samples"
    
    # Return mock JSON response matching what the real app would produce
    return {
        "prediction": pred,
        "confidence": round(random.uniform(88.0, 98.5), 1),
        "adulteration_level": f"{level}",
        "adulteration_percentage": adulteration,
        "purity_score": purity,
        "primary_adulterant": primary_adul,
        "fssai_compliance": compliance,
        "grain_metrics": {
            "avg_length_mm": round(random.uniform(5.5, 7.5), 1),
            "avg_aspect_ratio": round(random.uniform(2.1, 3.4), 1),
            "whiteness_index": random.randint(70, 85)
        },
        "recommendation": f"Batch {'ACCEPTED' if compliance == 'PASS' else 'REJECTED — exceeds FSSAI 5% threshold'}",
        "processing_time_ms": int(random.uniform(2400, 2600))
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
