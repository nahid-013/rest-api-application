from fastapi import Header, HTTPException, status, Depends

from .settings import settings


async def api_key_auth(x_api_key: str | None = Header(default=None)):
    if x_api_key is None or x_api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )
    return True


