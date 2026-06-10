from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def health():
    return {"status": "healthy"}

@app.post("/generate-response")
def generate_response(payload: dict):
    prompt = payload.get("prompt", "")

    return {
        "response": f"Processed: {prompt}"
    }