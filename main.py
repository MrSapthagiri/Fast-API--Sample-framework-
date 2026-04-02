from fastapi import FastAPI
from routes import router
from config import APP_NAME, VERSION, DEBUG, HOST, PORT

app = FastAPI(title=APP_NAME, version=VERSION, debug=DEBUG)

app.include_router(router)
