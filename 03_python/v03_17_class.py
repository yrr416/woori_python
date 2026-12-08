# 클래스: 객체를 만드는 설계도
# 생성자: 객체 생성 시 자동 실행
# 속성: 객체가 가진 값
# 메서드: 클래스 안에서 정의한 함수
# 객체: 클래스로 만든 제품

# 클래스 정의 - (븡어빵 만들기)
# class Bbang:
#     def __init__(self, flavor, price): # 생성자
#         self.flavor = flavor    #속성
#         self.price = price      #속성
    
#     def introduce(self):
#         print(f"이건 {self.flavor} 붕어빵이고, {self.price} 원입니다.")
        
# 객체 생성 - 클래스로 제품 만들기
# red_been = Bbang("팥", 300)

# 메서드 호출
# red_been.introduce() # 이건 팥 붕어방이고, 300원입니다.

# 자유롭게 클래스 생성    1) 타입 힌트, 반환 힌트, 독스트링
#                       2) 속성 3, 메서드 2, 객체 2, 메서드 호출 2

class Animal:
    def __init__(self, kind, legs, habitat):
        self.kind = kind
        self.legs = legs
        self.habitat = habitat
        
    def introduce(self):
        print(f"나는 {self.kind} 라는 동물이고, 다리는 {self.legs} 개이며, {self.habitat} 에서 살아.")
        
    def info(self):
        print(f"이 친구는 {self.kind} 라는 동물이고, 다리는 {self.legs} 개이며, {self.habitat} 에서 살아.")
                

dog = Animal("강아지", 4, "육지")
# cat = Animal("고양이", 4, "육지")
crab = Animal("게", 10, "바다")
# shark = Animal("상어", 0, "바다")
# eagle = Animal("독수리", 2, "하늘")
# sparrow = Animal("새", 2, "하늘")

dog.introduce()
crab.info()
