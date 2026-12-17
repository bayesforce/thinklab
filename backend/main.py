from fastapi import FastAPI

app = FastAPI(title="ThinkLab API")


@app.get("/api")
def welcome() -> dict[str, str]:
    return {"message": "Welcome to the ThinkLab API."}
