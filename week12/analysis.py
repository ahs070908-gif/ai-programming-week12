import pandas as pd


def 정제(df):
    # 원본 데이터를 보호하기 위해 복사본을 생성한다.
    df = df.copy()

    # 1단계: 점수가 비어 있는 행을 삭제한다.
    df = df.dropna(subset=["점수"])
    print("1단계 후 남은 행 수:", len(df))

    # 2단계: 모든 열이 완전히 같은 중복 행을 삭제한다.
    df = df.drop_duplicates()
    print("2단계 후 남은 행 수:", len(df))

    # 3단계: 반과 과목의 앞뒤 공백을 제거한다.
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("3단계 후 남은 행 수:", len(df))

    # 4단계: 점수가 0 이상 100 이하인 행만 남긴다.
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("4단계 후 남은 행 수:", len(df))

    # 점수의 자료형을 정수형으로 변환한다.
    df["점수"] = df["점수"].astype(int)

    return df


# 반별 평균을 계산하는 함수
def 반별평균(df):
    return df.groupby("반")["점수"].mean()


if __name__ == "__main__":

    df = pd.read_csv("scores_2026.csv", dtype={"학번": str})

    print("정제 전 행 수:", len(df))

    result = 정제(df)

    print("최종 행 수:", len(result))
    print(result)

    수학 = result[result["과목"] == "수학"]
    print("남은 행 수:", len(수학))

    print(반별평균(result))

    print(result.groupby(["과목", "반"])["점수"].mean())

    통계 = result.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)
    print(통계)

    # 합계 일치 검증
    print(result.groupby("반")["점수"].sum().sum())
    print(result["점수"].sum())

    print(result.groupby("반")["점수"].count().sum())
    print(len(result))

    # 스팟 체크
    print(result[(result["반"] == "1반") &
                 (result["과목"] == "수학")]["점수"])

    # STEP 4: 손계산 결과 검증
    print("\n===== mini.csv 검증 =====")

    미니 = 정제(pd.read_csv("mini.csv"))

    print("정제 후 행 수:", len(미니))
    print("반별 평균:")
    print(반별평균(미니))
