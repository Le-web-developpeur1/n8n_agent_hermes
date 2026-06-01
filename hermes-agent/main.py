from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello Hermes!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

@app.post("/generate")
async def generate_post(req: Request):
    data = await req.json()
    prompt = data.get("prompt")
    image_url = data.get("image_url")
  

    return {
        "postText": f"{prompt} \n \n \n🚀 Rejoignez-nous pour plus de contenu exclusif ! \n Abonnez-vous à notre page et ne manquez aucune mise à jour.",
        "image_url": image_url
    }
