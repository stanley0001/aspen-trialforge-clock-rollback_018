from fastapi import APIRouter, Depends

from trialforge import auth, clock, models
from trialforge.schemas import TimeOverrideRequest, TimeOverrideResponse

router = APIRouter()


@router.post("/debug/time-override", response_model=TimeOverrideResponse)
def set_clock(
    body: TimeOverrideRequest,
    current_user: models.User = Depends(auth.get_current_user),
):
    clock.set_override(body.timestamp)
    return TimeOverrideResponse(ok=True, clock=clock.get_now().isoformat())


@router.delete("/debug/time-override")
def reset_clock(current_user: models.User = Depends(auth.get_current_user)):
    clock.clear_override()
    return {"ok": True, "clock": clock.get_now().isoformat()}
