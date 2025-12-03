from fastapi import FastAPI
from routes.linkedin import router as linkedin_router
from routes.facebook import router as facebook_router

app = FastAPI()

app.include_router(linkedin_router)
app.include_router(facebook_router)


@app.get("/")
def home():
    return {
        "linkedin_login": "/auth/linkedin/login",
        "facebook_login": "/auth/facebook/login"
    }
 