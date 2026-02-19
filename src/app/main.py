from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from src.app.shared.clients.db_management import create_db_and_tables
from src.app.shared.utils.returnUtils import ResponseUtils
from src.app.user_management.user_management import user_management_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    print("On start")
    yield
    print("On Stop")


fast_api_app = FastAPI(title="Book Manament", version="1.0.0", lifespan=lifespan)

fast_api_app.include_router(user_management_router)


origins = [
    "http://localhost",
    "http://localhost:3000",
]

fast_api_app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@fast_api_app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    first_error = exc.errors()[0]

    return ResponseUtils.get_error_response(
        status_code=422,
        message={
            "content": {
                "error": first_error["msg"],
                "field": ".".join(str(x) for x in first_error["loc"]),
            }
        },
    )


# Run with: uvicorn src.app.main:app --reload
if __name__ == "__main__":
    uvicorn.run(fast_api_app, host="0.0.0.0", port=8000)
