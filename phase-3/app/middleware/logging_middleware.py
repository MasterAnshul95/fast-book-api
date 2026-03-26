import time
from starlette.middleware.base import BaseHTTPMiddleware

class Loggingmiddleware(BaseHTTPMiddleware):
    async def dispatch(self,request,call_next):
        start = time.time()
        response = call_next(request)
        process_time = time.time() - start

        print(f"{request.method}{request.url} completed in {process_time:.4f}s")

        return response