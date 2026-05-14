from fastapi import APIRouter, Depends

from trialforge import auth, clock, models
from trialforge.schemas import SubscriptionStatus

router = APIRouter()


def _trial_active(sub: models.Subscription) -> bool:
    if sub.plan != "free_trial" or sub.trial_expires_at is None:
        return False
    return sub.trial_expires_at > clock.get_now()


@router.get("/subscriptions/me/status", response_model=SubscriptionStatus)
def my_status(current_user: models.User = Depends(auth.get_current_user)):
    sub = models.store.get_sub(current_user.user_id)
    trial_active = _trial_active(sub)
    features_enabled = trial_active or sub.plan == "paid"
    return SubscriptionStatus(
        plan=sub.plan,
        trial_active=trial_active,
        trial_expires_at=sub.trial_expires_at.isoformat() if sub.trial_expires_at else None,
        paid_until=sub.paid_until.isoformat() if sub.paid_until else None,
        features_enabled=features_enabled,
    )
