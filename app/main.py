from fastapi import FastAPI
from app.core.config import settings

# Sentry（任意）
try:
    if settings.SENTRY_DSN:
        import sentry_sdk
        from sentry_sdk.integrations.asgi import SentryAsgiMiddleware
        sentry_sdk.init(dsn=settings.SENTRY_DSN, traces_sample_rate=1.0)
except Exception:
    pass

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
