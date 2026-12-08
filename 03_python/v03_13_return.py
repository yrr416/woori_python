import pyfiglet

# def print_figlet(sentence: str) -> None:
#     """_
#     입력된 문자열을 pyfiglet 형식으로 출력함
#     \n 매개 변수: sentence(str) — 출력할 문자열
#     \n 반환값: None (출력만 수행)
#     """
#     py_sentence = pyfiglet.figlet_format(sentence)
#     print(py_sentence)

# print_figlet("Hello")

# _   _      _ _
# | | | | ___| | | ___
# | |_| |/ _ \ | |/ _ \
# |  _  |  __/ | | (_) |
# |_| |_|\___|_|_|\___/

def print_figlet(sentence: str):
    """_
    입력된 문자열을 pyfiglet 형식으로 출력함
    \n 매개 변수: sentence(str) — 출력할 문자열
    \n 반환값: None (출력만 수행)
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    # print(py_sentence)
    return py_sentence
    

print_figlet("Hello") # 값 출력 안 나옴

# 값이 출력되도록 만들기
# print(print_figlet("Hello")) # 값 출력 됨

result = print_figlet("Hello") # 값 출력 됨
print(result)
