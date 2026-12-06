"""기능 2. 학습시간 구간을 바꿔 가며 예측 성적과 향상 폭을 계산한다."""

from model_io import predict_score

STUDY_LABEL = {
    1: "주 2시간 미만",
    2: "주 2~5시간",
    3: "주 5~10시간",
    4: "주 10시간 초과",
}
# 구간 대표 시간(시간/주). 보고서의 '학습 투자 대비 성적' 계산에 사용한다.
STUDY_HOURS = {1: 1.0, 2: 3.5, 3: 7.5, 4: 12.0}


def run_study(model, meta, student):
    current = int(student["studytime"])
    print("\n[기능 2] 학습시간별 성적 변화")
    print(f"  현재 학습시간: {current} ({STUDY_LABEL[current]})")
    rows = []
    for level in (1, 2, 3, 4):
        trial = dict(student)
        trial["studytime"] = level
        score = predict_score(model, trial)
        rows.append((level, score))

    base = next(score for level, score in rows if level == current)
    print(f"  {'구간':<6}{'학습량':<16}{'예측 G3':>10}{'현재 대비':>12}")
    best_level, best_score = current, base
    for level, score in rows:
        delta = score - base
        mark = " ← 현재" if level == current else ""
        print(
            f"  {level:<6}{STUDY_LABEL[level]:<16}{score:10.2f}{delta:+12.2f}{mark}"
        )
        if score > best_score:
            best_level, best_score = level, score

    gain = best_score - base
    extra_hours = STUDY_HOURS[best_level] - STUDY_HOURS[current]
    print(f"\n  가장 높은 예측 성적: 구간 {best_level} ({STUDY_LABEL[best_level]}) → {best_score:.2f}점")
    if extra_hours > 0 and gain > 0.05:
        print(f"  주당 약 {extra_hours:.1f}시간을 더 쓰면 예측 성적이 {gain:.2f}점 오릅니다.")
        print(f"  추가 1시간당 약 {gain / extra_hours:.3f}점입니다.")
    elif gain <= 0.05:
        print("  학습시간을 늘려도 이 학생의 예측 성적 향상은 작습니다.")
        print("  1·2차 성적(G1, G2)의 영향이 훨씬 큽니다.")
    else:
        print("  현재 학습시간이 이미 예측 성적이 가장 높은 구간입니다.")
    return rows
