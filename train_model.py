"""학생 기말 성적(G3) 회귀 모델을 학습하고 joblib으로 저장한다."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "student-por.csv"
MODEL_PATH = ROOT / "models" / "grade_model.joblib"
META_PATH = ROOT / "models" / "grade_meta.joblib"

FEATURES = ["G1", "G2", "studytime", "failures", "absences", "goout", "Medu"]
TARGET = "G3"
RANDOM_STATE = 42
TEST_SIZE = 0.2


def load_frame():
    df = pd.read_csv(DATA_PATH, sep=";")
    missing = [c for c in FEATURES + [TARGET] if c not in df.columns]
    if missing:
        raise SystemExit(f"데이터에 필요한 열이 없습니다: {missing}")
    return df


def evaluate(name, model, x_train, x_test, y_train, y_test):
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("model", model),
    ])
    pipe.fit(x_train, y_train)
    pred = pipe.predict(x_test)
    metrics = {
        "name": name,
        "r2": float(r2_score(y_test, pred)),
        "mae": float(mean_absolute_error(y_test, pred)),
        "rmse": float(mean_squared_error(y_test, pred) ** 0.5),
    }
    return pipe, metrics


def main():
    df = load_frame()
    x = df[FEATURES]
    y = df[TARGET]
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    candidates = [
        ("LinearRegression", LinearRegression()),
        ("Ridge(alpha=3)", Ridge(alpha=3.0)),
        (
            "RandomForest",
            RandomForestRegressor(
                n_estimators=200, max_depth=6, random_state=RANDOM_STATE
            ),
        ),
        (
            "GradientBoosting",
            GradientBoostingRegressor(
                n_estimators=150,
                max_depth=2,
                learning_rate=0.08,
                random_state=RANDOM_STATE,
            ),
        ),
    ]

    best_pipe = None
    best_metrics = None
    rows = []
    for name, model in candidates:
        pipe, metrics = evaluate(name, model, x_train, x_test, y_train, y_test)
        rows.append(metrics)
        print(
            f"{name:22} R2={metrics['r2']:.4f}  "
            f"MAE={metrics['mae']:.3f}  RMSE={metrics['rmse']:.3f}"
        )
        if best_metrics is None or metrics["r2"] > best_metrics["r2"]:
            best_pipe = pipe
            best_metrics = metrics

    if best_metrics["r2"] < 0.80:
        raise SystemExit(
            f"최고 R2가 0.80 미만입니다: {best_metrics['r2']:.4f}. 모델을 저장하지 않습니다."
        )

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_pipe, MODEL_PATH)

    meta = {
        "features": FEATURES,
        "target": TARGET,
        "dataset": "UCI Student Performance (student-por.csv)",
        "source": "https://archive.ics.uci.edu/dataset/320/student+performance",
        "n_rows": int(len(df)),
        "n_train": int(len(x_train)),
        "n_test": int(len(x_test)),
        "best_model": best_metrics["name"],
        "test_r2": best_metrics["r2"],
        "test_mae": best_metrics["mae"],
        "test_rmse": best_metrics["rmse"],
        "comparison": rows,
        "g3_mean": float(y.mean()),
        "g3_std": float(y.std()),
        "g3_q25": float(y.quantile(0.25)),
        "g3_q50": float(y.quantile(0.50)),
        "g3_q75": float(y.quantile(0.75)),
        "g3_q90": float(y.quantile(0.90)),
        "pass_line": 10.0,
        "feature_help": {
            "G1": "1학기(1차) 성적, 0~20",
            "G2": "2학기 중간(2차) 성적, 0~20",
            "studytime": "주당 학습시간 구간 1(<2h) 2(2~5h) 3(5~10h) 4(>10h)",
            "failures": "과거 낙제 과목 수 0~3 (3은 3회 이상)",
            "absences": "결석 횟수 0~93",
            "goout": "친구와 외출 빈도 1(낮음)~5(높음)",
            "Medu": "어머니 교육수준 0(없음)~4(고등교육)",
        },
    }
    joblib.dump(meta, META_PATH)
    print(f"\n선택 모델: {best_metrics['name']}")
    print(f"테스트 R2: {best_metrics['r2']:.4f} (기준 0.80 이상)")
    print(f"저장: {MODEL_PATH}")
    print(f"메타: {META_PATH}")


if __name__ == "__main__":
    main()
