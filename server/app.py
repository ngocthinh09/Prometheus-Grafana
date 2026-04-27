import logging
import time
import logging
from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
from prometheus_client import Counter, Histogram, Gauge, make_asgi_app

try:
    from model.iris_model import predict
except ImportError:
    logging.warning("Could not import 'model.iris_model'. Using mock prediction for testing")

    def predict(features):
        return int(features[0]) % 3

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

REQUEST_TOTAL = Counter(
    name = 'inference_requests_total',
    documentation = 'Total inference requests',
    labelnames = ['method', 'endpoint', 'status']
)

DURATION_SECONDS = Histogram(
    name='inference_duration_seconds',
    documentation='Inference duration in seconds',
    labelnames=['method', 'endpoint'],
    buckets=[0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1.0]
)

PREDICTION_OUTPUT = Counter(
    name = 'prediction_output_total',
    documentation = 'Prediction class distribution',
    labelnames = ['class']
)

MODEL_LOADED = Gauge(
    name = 'model_loaded',
    documentation = 'Model load status'
)
MODEL_LOADED.set(1)

@app.middleware('http')
async def monitor_requests(request: Request, call_next):
    method = request.method
    path = request.url.path

    if path == '/metrics':
        return await call_next(request)

    start_time = time.time()
    status_code = 500

    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    except Exception as e:
        logger.error(f'Internal Server Error: {e}')
        raise e
    finally:
        process_time = time.time() - start_time

        REQUEST_TOTAL.labels(
            method=method,
            endpoint=path,
            status=status_code
        ).inc()

        DURATION_SECONDS.labels(
            method=method,
            endpoint=path
        ).observe(process_time)

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

class FeaturesInput(BaseModel):
    features: list[float]

@app.post("/predict")
def inference(input: FeaturesInput):
    prediction = predict(input.features)
    PREDICTION_OUTPUT.labels(str(int(prediction))).inc()
    return { 'prediction': int(prediction) }