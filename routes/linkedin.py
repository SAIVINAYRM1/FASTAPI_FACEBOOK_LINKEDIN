print("🔥 USING LINKEDIN FILE FROM:", __file__)

from fastapi import APIRouter
from fastapi.responses import RedirectResponse
import urllib.parse
from core.config import settings
from utils.http_client import http_post, http_get

router = APIRouter(prefix="/auth/linkedin")

LINKEDIN_AUTH_URL = "https://www.linkedin.com/oauth/v2/authorization"
LINKEDIN_TOKEN_URL = "https://www.linkedin.com/oauth/v2/accessToken"
LINKEDIN_USERINFO_URL = "https://api.linkedin.com/v2/userinfo"

print("🔥 LOADED: app/oauth/linkedin.py")

# ---------- FIXED LOGIN ----------
@router.get("/login")
def linkedin_login():
    print("🔥 CORRECT LINKEDIN LOGIN ROUTE LOADED")

    params = {
        "response_type": "code",
        "client_id": settings.LINKEDIN_CLIENT_ID,
        "redirect_uri": settings.LINKEDIN_REDIRECT_URI,
        "scope": "openid profile email"
    }

    url = f"{LINKEDIN_AUTH_URL}?{urllib.parse.urlencode(params)}"
    print("Generated URL:", url)

    return RedirectResponse(url=url)

# ---------- CALLBACK ----------
@router.get("/callback")
def linkedin_callback(code: str):
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "client_id": settings.LINKEDIN_CLIENT_ID,
        "client_secret": settings.LINKEDIN_CLIENT_SECRET,
        "redirect_uri": settings.LINKEDIN_REDIRECT_URI
    }

    token_response = http_post(LINKEDIN_TOKEN_URL, data=data).json()
    access_token = token_response.get("access_token")

    headers = {"Authorization": f"Bearer {access_token}"}
    profile = http_get(LINKEDIN_USERINFO_URL, headers=headers).json()

    return {
        "message": "Login with LinkedIn successful",
        "user_id": profile.get("sub"),
        "name": profile.get("name"),
        "email": profile.get("email")
    }
