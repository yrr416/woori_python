#기본 구조 - ValueError
user_input= input("미터 값을 입력해주세요: ")
# print(user_input50)

try:
    # meter 값을 feet 값으로 변환 (3.28084)
    meter = float(user_input)
    feet = meter * 3.28084
    print(f"{meter}m는 {feet:.2f}ft입니다.") # 50.00m는 164.04ft입니다.
except ValueError:
    print("숫자만 입력해주세요.") # 숫자만 입력해주세요.