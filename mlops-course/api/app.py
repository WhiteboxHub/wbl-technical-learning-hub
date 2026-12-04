"""Hyderabad House-Price Prediction API (FastAPI with stdlib fallback)."""

import json
import os
import pickle
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from features import LOCATIONS, build_feature_matrix  # noqa: E402
from model_def import HousePriceModel  # noqa: E402, F401 - needed for unpickling

MODEL_PATH = Path(os.environ.get("MODEL_PATH", ROOT / "models" / "model.pkl"))
METRICS_PATH = Path(os.environ.get("METRICS_PATH", ROOT / "metrics.json"))
DRIFT_PATH = Path(os.environ.get("DRIFT_PATH", ROOT / "drift_report.json"))


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Run src/train.py first.")
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


def predict_one(location: str, sqft: float, bedrooms: int, age_years: float) -> dict:
    if location not in LOCATIONS:
        raise ValueError(f"Unknown location '{location}'. Choose from: {LOCATIONS}")
    if sqft < 300 or sqft > 15000:
        raise ValueError("sqft must be between 300 and 15000")
    if bedrooms < 1 or bedrooms > 10:
        raise ValueError("bedrooms must be between 1 and 10")
    if age_years < 0 or age_years > 100:
        raise ValueError("age_years must be between 0 and 100")

    model = load_model()
    df = pd.DataFrame([{
        "location": location,
        "sqft": float(sqft),
        "bedrooms": float(bedrooms),
        "age_years": float(age_years),
    }])
    X = build_feature_matrix(df)
    pred_lakhs = round(float(model.predict(X)[0]), 2)
    pred_inr = int(round(pred_lakhs * 100000))
    return {
        "location": location,
        "sqft": sqft,
        "bedrooms": bedrooms,
        "age_years": age_years,
        "predicted_price_lakhs": pred_lakhs,
        "predicted_price_inr": pred_inr,
        "formatted_inr": f"₹{pred_inr:,}",
        "model_version": getattr(model, "model_version", "v1"),
    }


def read_json_if_exists(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


try:
    from fastapi import FastAPI, HTTPException
    from fastapi.middleware.cors import CORSMiddleware
    from pydantic import BaseModel, Field

    class HouseInput(BaseModel):
        location: str = Field(..., example="Hyderabad" if False else "Gachibowli")
        sqft: float = Field(..., ge=300, le=15000, example=1500)
        bedrooms: int = Field(..., ge=1, le=10, example=3)
        age_years: float = Field(..., ge=0, le=100, example=5)

    app = FastAPI(
        title="Hyderabad House-Price Prediction API",
        description="MLOps Demo API serving versioned DVC/MLflow house-price models.",
        version="1.0.0",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health")
    def health():
        return {
            "status": "ok",
            "model_exists": MODEL_PATH.exists(),
            "locations": LOCATIONS,
        }

    @app.get("/model-info")
    def model_info():
        metrics = read_json_if_exists(METRICS_PATH)
        drift = read_json_if_exists(DRIFT_PATH)
        return {
            "model_path": str(MODEL_PATH),
            "metrics": metrics,
            "drift": drift,
            "locations": LOCATIONS,
        }

    @app.post("/predict")
    def predict(payload: HouseInput):
        try:
            return predict_one(
                payload.location,
                payload.sqft,
                payload.bedrooms,
                payload.age_years,
            )
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc))
        except FileNotFoundError as exc:
            raise HTTPException(status_code=503, detail=str(exc))

except ImportError:
    app = None


def run_stdlib_server(host: str = "0.0.0.0", port: int = 8000) -> None:
    """Fallback HTTP server when FastAPI/uvicorn is not installed."""
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    class Handler(BaseHTTPRequestHandler):
        def _send(self, code: int, body: dict):
            raw = json.dumps(body).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_OPTIONS(self):
            self._send(200, {"status": "ok"})

        def do_GET(self):
            if self.path == "/health":
                self._send(200, {"status": "ok", "model_exists": MODEL_PATH.exists(), "locations": LOCATIONS})
            elif self.path == "/model-info":
                self._send(200, {
                    "model_path": str(MODEL_PATH),
                    "metrics": read_json_if_exists(METRICS_PATH),
                    "drift": read_json_if_exists(DRIFT_PATH),
                    "locations": LOCATIONS,
                })
            else:
                self._send(404, {"detail": "Not found"})

        def do_POST(self):
            if self.path != "/predict":
                self._send(404, {"detail": "Not found"})
                return
            length = int(self.headers.get("Content-Length", "0"))
            try:
                data = json.loads(self.rfile.read(length).decode("utf-8"))
                result = predict_one(
                    data["location"],
                    float(data["sqft"]),
                    int(data["bedrooms"]),
                    float(data["age_years"]),
                )
                self._send(200, result)
            except (KeyError, TypeError, ValueError) as exc:
                self._send(422, {"detail": str(exc)})
            except FileNotFoundError as exc:
                self._send(503, {"detail": str(exc)})

    print(f"[api] Serving fallback HTTP server on http://{host}:{port}")
    ThreadingHTTPServer((host, port), Handler).serve_forever()


if __name__ == "__main__":
    if app is not None:
        import uvicorn
        uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
    else:
        run_stdlib_server(port=int(os.environ.get("PORT", "8000")))
