"""tipmtiles application."""

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from tipmtiles.factory import TilerFactory
from tipmtiles.settings import ApiSettings

settings = ApiSettings()


app = FastAPI(
    title="TiPMTiles",
    openapi_url="/api",
    docs_url="/api.html",
    root_path=settings.root_path,
    description="""

**Source Code**: <a href="https://github.com/developmentseed/tipmtiles" target="_blank">https://github.com/developmentseed/tipmtiles</a>

    """,
)

# Set all CORS enabled origins
if settings.cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["GET", "OPTIONS"],
        allow_headers=["*"],
    )

tiler = TilerFactory(with_map=True, with_wmts=True)
app.include_router(tiler.router, tags=["PMTiles"])


@app.get(
    "/healthz",
    description="Health Check.",
    summary="Health Check.",
    operation_id="healthCheck",
    tags=["Health Check"],
)
def ping():
    """Health check."""
    return {"ping": "pong!"}
