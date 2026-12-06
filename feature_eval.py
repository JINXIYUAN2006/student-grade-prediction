"""기능 3. 예측 성적을 데이터셋 분포와 비교해 우수성을 평가한다."""

from model_io import predict_score


def band(score):
    if score >= 16:
        return "매우 우수 (16~20)"
    if score >= 14:
        return "우수 (14~15)"
    if score >= 10:
        return "보통·합격 (10~13)"
    return "미달 (0~9)"


def run_eval(model, meta, student):
    score = predict_score(model, student)
    mean = meta["g3_mean"]
    print("\n[기능 3] 성적 우수성 평가")
    print(f"  예측 기말 성적: {score:.2f} / 20")
    print(f"  등급: {band(score)}")
    print(f"  데이터셋 평균 {mean:.2f}점 대비: {score - mean:+.2f}점")

    if score >= meta["g3_q90"]:
        position = "상위 약 10% (90백분위 이상)"
    elif score >= meta["g3_q75"]:
        position = "상위 약 25% (75백분위 이상)"
    elif score >= meta["g3_q50"]:
        position = "중위 이상 (50백분위 이상)"
    elif score >= meta["g3_q25"]:
        position = "중하위 (25~50백분위)"
    else:
        position = "하위 약 25% (25백분위 미만)"
    print(f"  포르투갈어 수업 649명 분포에서의 위치: {position}")
    print(
        "  참고 분위수: "
        f"25%={meta['g3_q25']:.0f}, 50%={meta['g3_q50']:.0f}, "
        f"75%={meta['g3_q75']:.0f}, 90%={meta['g3_q90']:.0f}"
    )

    if score >= meta["pass_line"] and score >= mean:
        comment = "합격이 예상되고, 전체 평균보다 높은 성적입니다."
    elif score >= meta["pass_line"]:
        comment = "합격은 예상되지만, 전체 평균보다는 낮습니다."
    else:
        gap = meta["pass_line"] - score
        comment = f"합격선보다 {gap:.2f}점 낮아 보충 학습이 필요합니다."
    print(f"  평가: {comment}")
    return score
