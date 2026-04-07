import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.routers import main_router

app = FastAPI()
app.include_router(main_router)

@app.get("/", response_class=HTMLResponse)
def root():
    return "<h1>Poke API v1.0</h1>"

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
