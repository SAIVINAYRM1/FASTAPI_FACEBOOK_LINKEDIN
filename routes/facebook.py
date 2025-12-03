from fastapi import APIRouter
from fastapi.responses import RedirectResponse
import urllib.parse
from core.config import settings
from utils.http_client import http_get

router = APIRouter(prefix="/auth/facebook")

FACEBOOK_AUTH_URL = "https://www.facebook.com/v12.0/dialog/oauth"
FACEBOOK_TOKEN_URL = "https://graph.facebook.com/v12.0/oauth/access_token"
FACEBOOK_USERINFO_URL = "https://graph.facebook.com/me"


@router.get("/login")
def facebook_login():
    params = {
        "client_id": settings.FACEBOOK_CLIENT_ID,
        "redirect_uri": settings.FACEBOOK_REDIRECT_URI,
        "scope": "email,public_profile",
        "response_type": "code"
    }

    url = f"{FACEBOOK_AUTH_URL}?{urllib.parse.urlencode(params)}"
    return RedirectResponse(url=url)


@router.get("/callback")
def facebook_callback(code: str):
    # Step 1: Exchange the code for a token
    params = {
        "client_id": settings.FACEBOOK_CLIENT_ID,
        "client_secret": settings.FACEBOOK_CLIENT_SECRET,
        "redirect_uri": settings.FACEBOOK_REDIRECT_URI,
        "code": code
    }

    token_response = http_get(f"{FACEBOOK_TOKEN_URL}?{urllib.parse.urlencode(params)}").json()
    access_token = token_response.get("access_token")

    # Step 2: Fetch user profile
    user_params = {
        "fields": "id,name,email",
        "access_token": access_token
    }

    profile = http_get(f"{FACEBOOK_USERINFO_URL}?{urllib.parse.urlencode(user_params)}").json()

    return {
        "message": "Login with Facebook successful",
        "user_id": profile.get("id"),
        "name": profile.get("name"),
        "email": profile.get("email")
    }
