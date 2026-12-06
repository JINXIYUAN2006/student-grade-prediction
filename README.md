# 학생 기말 성적 예측

UCI Student Performance(포르투갈어 수업, 649명)로 기말 성적 G3(0~20)를 회귀 예측하는 CLI입니다.

## 실행

```bash
pip install -r requirements.txt
python train_model.py
python app.py
python app.py --demo
```

## 파일

| 파일 | 역할 |
|---|---|
| `train_model.py` | 모델 학습, 비교, `models/grade_model.joblib` 저장 |
| `app.py` | 저장된 모델을 불러 쓰는 응용 프로그램 |
| `feature_predict.py` | 기능 1. 기말 성적 예측 |
| `feature_study.py` | 기능 2. 학습시간별 성적 변화 |
| `feature_eval.py` | 기능 3. 성적 우수성 평가 |

데이터: [UCI Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance)의 `student-por.csv`.

모델·앱 분리와 joblib 저장 방식은 강의 예시 저장소 [cqsong0730/ds_and_ai](https://github.com/cqsong0730/ds_and_ai)의 과제 예시를 참고했다.
