# ============================================================
# 02. 함수 (function)
# ------------------------------------------------------------
# 함수 = 자주 쓰는 코드에 이름을 붙여 둔 '레시피'
#   def 함수이름(매개변수):    <- 레시피 정의 (재료 목록)
#       실행할 코드
#       return 결과            <- 완성된 요리를 돌려줌
#
#   함수이름(인자)             <- 레시피대로 요리하기 (호출)
# ============================================================


def show(title):
    print(f"\n===== {title} =====")


# ------------------------------------------------------------
# 1. 가장 기본: 입력 없음, 반환 없음
# ------------------------------------------------------------
show("1. 기본 함수")


def say_hello():
    print("안녕하세요!")


say_hello()      # 호출할 때마다 실행된다
say_hello()


# ------------------------------------------------------------
# 2. 매개변수와 반환값
# ------------------------------------------------------------
show("2. 매개변수와 return")


def add(a, b):          # a, b = 매개변수 (받는 쪽)
    return a + b        # return: 결과를 돌려주고 함수 종료


result = add(3, 5)      # 3, 5 = 인자 (주는 쪽)
print("add(3, 5) =", result)


# return 이 없으면 None 을 돌려준다
def no_return():
    x = 1


print("return 없는 함수의 결과:", no_return())


# return 으로 여러 값 돌려주기 (실제로는 튜플 하나)
def min_max(numbers):
    return min(numbers), max(numbers)


low, high = min_max([4, 9, 1, 7])
print("최소:", low, "최대:", high)


# ------------------------------------------------------------
# 3. 기본값 매개변수 / 키워드 인자
# ------------------------------------------------------------
show("3. 기본값과 키워드 인자")


def greet(name, greeting="안녕"):     # greeting 을 안 주면 "안녕"
    print(f"{greeting}, {name}!")


greet("철수")                          # 안녕, 철수!
greet("영희", "반가워")                 # 반가워, 영희!
greet(greeting="좋은 아침", name="민수")  # 이름을 붙이면 순서 상관없음


# ------------------------------------------------------------
# 4. 가변 인자 *args, **kwargs
# ------------------------------------------------------------
show("4. *args 와 **kwargs")


def total(*args):              # *args: 개수 상관없이 받아서 '튜플'로 묶는다
    print("  args =", args)
    return sum(args)


print("합계:", total(1, 2))
print("합계:", total(1, 2, 3, 4, 5))


def profile(**kwargs):         # **kwargs: 이름=값 형태를 '딕셔너리'로 묶는다
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


profile(name="홍길동", age=20, city="서울")


# ------------------------------------------------------------
# 5. 변수의 범위 (scope): 지역 변수 vs 전역 변수
# ------------------------------------------------------------
show("5. 지역 / 전역 변수")

count = 0                      # 전역 변수: 파일 전체에서 보인다


def local_test():
    count = 100                # 지역 변수: 함수 안에서만 존재 (전역과 별개)
    print("  함수 안 count:", count)


local_test()
print("함수 밖 count:", count)   # 0 그대로


def global_test():
    global count               # 전역 변수를 직접 바꾸겠다고 선언
    count += 1


global_test()
print("global 사용 후 count:", count)   # 1
# 팁: global 은 코드 추적을 어렵게 하므로 되도록 return 으로 값을 돌려주자.


# ------------------------------------------------------------
# 6. docstring 과 타입 힌트
# ------------------------------------------------------------
show("6. docstring / 타입 힌트")


def bmi(weight: float, height_cm: float) -> float:
    """몸무게(kg)와 키(cm)를 받아 BMI 를 계산한다."""   # docstring: 함수 설명서
    height_m = height_cm / 100
    return round(weight / height_m ** 2, 1)


print("BMI:", bmi(70, 175))
print("설명서:", bmi.__doc__)
# 타입 힌트(: float, -> float)는 '안내'일 뿐 강제가 아니다.


# ------------------------------------------------------------
# 7. 람다 (lambda): 이름 없는 한 줄 함수
# ------------------------------------------------------------
show("7. lambda")

square = lambda x: x * x       # def square(x): return x * x 와 같다
print("square(4) =", square(4))

# 주로 정렬 기준처럼 '잠깐 쓰는 함수'로 쓴다
students = [("철수", 85), ("영희", 92), ("민수", 78)]
by_score = sorted(students, key=lambda s: s[1], reverse=True)
print("점수 높은 순:", by_score)

# map / filter 와 함께
nums = [1, 2, 3, 4, 5, 6]
print("2배:", list(map(lambda n: n * 2, nums)))
print("짝수만:", list(filter(lambda n: n % 2 == 0, nums)))


# ------------------------------------------------------------
# 8. 함수도 값이다: 변수에 담고, 인자로 넘길 수 있다
# ------------------------------------------------------------
show("8. 함수를 인자로 넘기기")


def apply(func, value):
    return func(value)


print("apply(len, 'python') =", apply(len, "python"))
print("apply(square, 7) =", apply(square, 7))


# ------------------------------------------------------------
# 9. 재귀 함수: 자기 자신을 다시 호출
# ------------------------------------------------------------
show("9. 재귀 함수")


def factorial(n):
    if n <= 1:                 # 종료 조건이 꼭 있어야 한다 (없으면 무한 호출)
        return 1
    return n * factorial(n - 1)


print("5! =", factorial(5))    # 5 * 4 * 3 * 2 * 1 = 120
