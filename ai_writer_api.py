from fastapi import FastAPI, Request
import os, requests

app = FastAPI()
api_key = os.getenv("DEEPSEEK_API_KEY")
api_url = os.getenv("DEEPSEEK_API_URL")

@app.post("/generate")
async def generate(req: Request):
    data = await req.json()
    title = data.get("title", "")
    prompt = data.get("prompt", "")
    payload = {"model": "deepseek-chat", "messages": [{"role": "user", "content": prompt}]}
    headers = {"Authorization": f"Bearer {api_key}"}
    r = requests.post(api_url, json=payload, headers=headers, timeout=20)
    text = r.json()["choices"][0]["message"]["content"].strip()
    return {"cta": text}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("services.ai_writer_api:app", host="0.0.0.0", port=8000)
