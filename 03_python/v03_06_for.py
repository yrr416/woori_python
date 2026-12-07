mix = [1, "hello", 3.14, True]

# for item in mix:
#     print(item)
# 1
# hello
# 3.14
# True

# for index, item in enumerate(mix):
#     print(index, item)
# 0 1
# 1 hello
# 2 3.14
# 3 True

for index, item in enumerate(mix):
    print(f"{index} : {item}")
# 0 : 1
# 1 : hello
# 2 : 3.14
# 3 : True