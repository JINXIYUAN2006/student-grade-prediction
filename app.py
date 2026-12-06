"""학생 성적 예측 CLI.

세 가지 기능
  1. 기말 성적 예측
  2. 학습시간별 성적 변화
  3. 성적 우수성 평가

모델은 train_model.py가 저장한 joblib 파일을 불러와 사용한다.
"""

import argparse

from feature_eval import run_eval
from feature_predict import run_predict
from feature_study import run_study
from inputs import read_student, sample_student
from model_io import load_artifacts


def run_all(model, meta, student):
    run_predict(model, meta, student)
    run_study(model, meta, student)
    run_eval(model, meta, student)


def menu(model, meta):
    print("학생 기말 성적 예측")
    print(f"모델: {meta['best_model']} | 테스트 R²={meta['test_r2']:.3f}")
    print(f"데이터: {meta['dataset']} ({meta['n_rows']}명)")
    while True:
        print("\n메뉴")
        print("  1. 기말 성적 예측")
        print("  2. 학습시간별 성적 변화")
        print("  3. 성적 우수성 평가")
        print("  4. 세 기능 한 번에 실행")
        print("  0. 종료")
        choice = input("선택: ").strip()
        if choice == "0":
            print("종료합니다.")
            return
        if choice not in {"1", "2", "3", "4"}:
            print("0~4 중에서 선택하세요.")
            continue
        student = read_student()
        if choice == "1":
            run_predict(model, meta, student)
        elif choice == "2":
            run_study(model, meta, student)
        elif choice == "3":
            run_eval(model, meta, student)
        else:
            run_all(model, meta, student)


def main():
    parser = argparse.ArgumentParser(description="학생 기말 성적 예측 CLI")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="예시 학생으로 세 기능을 한 번 실행하고 종료한다",
    )
    args = parser.parse_args()
    model, meta = load_artifacts()
    if args.demo:
        student = sample_student()
        print("예시 학생:", student)
        run_all(model, meta, student)
        return
    menu(model, meta)


if __name__ == "__main__":
    main()
