from fastapi import FastAPI

from app.controllers.state_population_controller import router as state_population_router

app = FastAPI(title="US States Population API", version="1.0.0")
app.include_router(state_population_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
