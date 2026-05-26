from fastapi import FastAPI
from backend.routes.subtasks import router as subtasks_router
from backend.database import engine
from backend.models import Base
from backend.routes.tasks import router as tasks_router
from backend.routes.statistics import router as statistics_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(statistics_router)
app.include_router(tasks_router)

@app.get("/")
def root():
    return {"message": "Todo API works"}
app.include_router(subtasks_router)