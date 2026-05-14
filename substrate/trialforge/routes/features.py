from fastapi import APIRouter, Depends, HTTPException

from trialforge import auth, clock, models

router = APIRouter()


def _has_access(sub: models.Subscription) -> bool:
    if sub.plan == "paid":
        return True
    if sub.plan == "free_trial" and sub.trial_expires_at is not None:
        return sub.trial_expires_at > clock.get_now()
    return False


@router.get("/features/reports")
def get_reports(current_user: models.User = Depends(auth.get_current_user)):
    sub = models.store.get_sub(current_user.user_id)
    if not _has_access(sub):
        raise HTTPException(status_code=402, detail="Trial expired. Please upgrade to access reports.")
    return {
        "reports": [
            {"id": "rpt-001", "title": "Monthly usage", "rows": 42},
            {"id": "rpt-002", "title": "Cohort retention", "rows": 17},
        ]
    }


@router.get("/features/exports")
def get_exports(current_user: models.User = Depends(auth.get_current_user)):
    sub = models.store.get_sub(current_user.user_id)
    if not _has_access(sub):
        raise HTTPException(status_code=402, detail="Trial expired. Please upgrade to access exports.")
    return {"exports": [{"id": "exp-001", "format": "csv"}]}
