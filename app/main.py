from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from app.api.chat import router as chat_router


app = FastAPI(
    title="Enterprise Knowledge Agent"
)


templates = Jinja2Templates(
    directory="app/templates"
)


@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request
        }
    )


app.include_router(chat_router)