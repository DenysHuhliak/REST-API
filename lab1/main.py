from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from api.endpoints import router as books_router

app = FastAPI(title="Library API", description="API для управління бібліотекою")

app.include_router(books_router)

@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")