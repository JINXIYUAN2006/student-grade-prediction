"""기능 1. 입력한 학생 정보로 기말 성적(G3)을 예측한다."""

from model_io import predict_score


def run_predict(model, meta, student):
    score = predict_score(model, student)
    print("\n[기능 1] 기말 성적 예측")
    print(f"  예측 기말 성적 G3: {score:.2f} / 20")
    print(f"  사용 모델: {meta['best_model']} (테스트 R²={meta['test_r2']:.3f})")
    passed = score >= meta["pass_line"]
    print(f"  합격선 {meta['pass_line']:.0f}점 기준: {'합격 예상' if passed else '미달 위험'}")
    return score
