"""저장된 회귀 모델과 메타데이터를 불러온다."""

from pathlib import Path

import joblib

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "grade_model.joblib"
META_PATH = ROOT / "models" / "grade_meta.joblib"


def load_artifacts():
    if not MODEL_PATH.exists() or not META_PATH.exists():
        raise SystemExit(
            "모델 파일이 없습니다. 먼저 python train_model.py 를 실행하세요."
        )
    model = joblib.load(MODEL_PATH)
    meta = joblib.load(META_PATH)
    return model, meta


def clip_score(value):
    return max(0.0, min(20.0, float(value)))


def predict_score(model, features):
    import pandas as pd

    names = list(getattr(model, "feature_names_in_", features.keys()))
    ordered = pd.DataFrame([{name: features[name] for name in names}])
    raw = float(model.predict(ordered)[0])
    return clip_score(raw)
