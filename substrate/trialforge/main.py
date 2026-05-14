from fastapi import FastAPI

from trialforge import models
from trialforge.routes.auth import router as auth_router
from trialforge.routes.debug import router as debug_router
from trialforge.routes.features import router as features_router
from trialforge.routes.subscriptions import router as subs_router

models.seed(models.store)

app = FastAPI(title="trialforge")
app.include_router(auth_router)
app.include_router(subs_router)
app.include_router(features_router)
app.include_router(debug_router)


@app.get("/healthz")
def healthcheck():
    return {"ok": True}
