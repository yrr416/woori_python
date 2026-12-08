def meters_to_feet(meters: float) -> float:
    """_
    미터 값을 피트 값으로 변환함
    \n 매개 변수: meters(float) — 미터 값
    \n 반환값: float — 피트 값
    """
    feet = meters * 3.28084
    return feet

while True:
    user_input = input("미터를 입력해주세요. :")
    try:
        meter = float(user_input)
        feet = meters_to_feet(meter)
        print(f"{meter}m는 {feet:.2f}ft입니다.")
        break
    except ValueError:
        print("숫자만 입력해주세요.")