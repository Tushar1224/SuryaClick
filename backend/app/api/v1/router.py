from fastapi import APIRouter

from app.modules import (
    analytics,
    assistant,
    auth,
    calculator,
    catalog,
    cms,
    dealers,
    leads,
    notifications,
    seo,
    users,
    virtual_room,
)

router = APIRouter()


@router.get("/", tags=["api"])
def api_version() -> dict[str, str]:
    return {"version": "v1"}


for module in (
    auth,
    users,
    catalog,
    cms,
    leads,
    dealers,
    calculator,
    assistant,
    virtual_room,
    seo,
    analytics,
    notifications,
):
    router.include_router(module.router)
