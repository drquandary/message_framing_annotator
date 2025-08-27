from fastapi import FastAPI
from .routes import router


app = FastAPI(title="Message Framing Annotator")

# Include API routes under /api
app.include_router(router, prefix='/api')


@app.get('/')
async def root():
    """Root endpoint providing basic project information."""
    return {'detail': 'Message Framing Annotator API'}
