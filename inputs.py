"""터미널에서 학생 특성을 입력받는다."""

FIELDS = [
    ("G1", "1차 성적 G1 (0~20)", 0, 20, True),
    ("G2", "2차 성적 G2 (0~20)", 0, 20, True),
    ("studytime", "주당 학습시간 구간 (1=<2h, 2=2~5h, 3=5~10h, 4=>10h)", 1, 4, False),
    ("failures", "과거 낙제 횟수 (0~3, 3은 3회 이상)", 0, 3, False),
    ("absences", "결석 횟수 (0~93)", 0, 93, False),
    ("goout", "외출 빈도 (1~5)", 1, 5, False),
    ("Medu", "어머니 교육수준 (0~4)", 0, 4, False),
]


def ask_float(label, low, high, allow_decimal):
    while True:
        text = input(f"  {label}: ").strip()
        try:
            value = float(text)
        except ValueError:
            print("    숫자를 입력하세요.")
            continue
        if not allow_decimal and abs(value - round(value)) > 1e-9:
            print("    정수를 입력하세요.")
            continue
        if value < low or value > high:
            print(f"    {low} 이상 {high} 이하로 입력하세요.")
            continue
        return value if allow_decimal else int(value)


def read_student():
    print("학생 정보를 입력하세요.")
    student = {}
    for key, label, low, high, decimal in FIELDS:
        student[key] = ask_float(label, low, high, decimal)
    return student


def sample_student():
    return {
        "G1": 12,
        "G2": 13,
        "studytime": 2,
        "failures": 0,
        "absences": 4,
        "goout": 3,
        "Medu": 3,
    }
