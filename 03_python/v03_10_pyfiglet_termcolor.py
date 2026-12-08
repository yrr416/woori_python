import pyfiglet
from termcolor import colored

# pyfiglet + colored를 동시에 적용한 문자 만들기
# py_color_sentence = colored(pyfiglet.figlet_format("Hello"), "red")
# print(py_color_sentence) 

# _   _      _ _          글자색 빨강
# | | | | ___| | | ___
# | |_| |/ _ \ | |/ _ \
# |  _  |  __/ | | (_) |
# |_| |_|\___|_|_|\___/ 

py_text = pyfiglet.figlet_format("Python")
py_color_sentence = colored(py_text, "yellow", "on_blue", ["bold"])
print(py_color_sentence)
