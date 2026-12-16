# ============================================================
# 03. 모듈 (module) 사용하기
# ------------------------------------------------------------
# 모듈 = 함수/변수/클래스를 모아 둔 .py 파일 하나
# 패키지 = 모듈 여러 개를 모아 둔 폴더
#
# 파이썬에는 설치 없이 바로 쓰는 '표준 라이브러리' 모듈이 많다.
# 이 파일에서는 표준 모듈만 사용한다 (pip 설치 불필요).
# ============================================================


def show(title):
    print(f"\n===== {title} =====")


# ------------------------------------------------------------
# 1. import 모듈        -> 모듈이름.기능 으로 사용
# ------------------------------------------------------------
show("1. import math")

import math

print("원주율:", math.pi)
print("루트 16:", math.sqrt(16))
print("올림 3.2:", math.ceil(3.2))
print("내림 3.8:", math.floor(3.8))


# ------------------------------------------------------------
# 2. from 모듈 import 기능  -> 모듈이름 없이 바로 사용
# ------------------------------------------------------------
show("2. from random import ...")

from random import randint, choice, shuffle

print("1~6 주사위:", randint(1, 6))
print("메뉴 뽑기:", choice(["짜장면", "짬뽕", "볶음밥"]))
cards = [1, 2, 3, 4, 5]
shuffle(cards)                        # 리스트 자체를 섞는다
print("섞은 카드:", cards)


# ------------------------------------------------------------
# 3. import 모듈 as 별명     -> 긴 이름을 짧게
# ------------------------------------------------------------
show("3. import datetime as dt")

import datetime as dt

now = dt.datetime.now()
print("현재 시각:", now.strftime("%Y-%m-%d %H:%M:%S"))
print("100일 뒤:", (now + dt.timedelta(days=100)).date())


# ------------------------------------------------------------
# 4. from 모듈 import 기능 as 별명
# ------------------------------------------------------------
show("4. from collections import Counter as C")

from collections import Counter as C

votes = ["A", "B", "A", "C", "A", "B"]
result = C(votes)
print("득표수:", result)
print("1등:", result.most_common(1))


# ------------------------------------------------------------
# 5. 자주 쓰는 표준 모듈 맛보기
# ------------------------------------------------------------
show("5. 자주 쓰는 표준 모듈")

import os
import sys
import time
import json

print("[os]   현재 작업 폴더:", os.getcwd())
print("[sys]  파이썬 버전:", sys.version.split()[0])

start = time.time()
time.sleep(0.2)                       # 0.2초 쉬기
print(f"[time] 걸린 시간: {time.time() - start:.2f}초")

text = json.dumps({"name": "홍길동", "age": 20}, ensure_ascii=False)
print("[json] 딕셔너리 -> 문자열:", text)


# ------------------------------------------------------------
# 6. 모듈 안을 들여다보기
# ------------------------------------------------------------
show("6. 모듈 탐색: dir(), help(), __file__")

# dir(): 모듈이 가진 이름 목록 ( _ 로 시작하는 내부용은 뺐다 )
print("math 에 있는 것 일부:", [n for n in dir(math) if not n.startswith("_")][:10])

# __file__: 모듈 파일이 실제로 어디 있는지
print("json 모듈 위치:", json.__file__)

# help(math.sqrt) 를 실행하면 사용법이 나온다 (출력이 길어서 주석 처리)
# help(math.sqrt)


# ------------------------------------------------------------
# 7. 정리
# ------------------------------------------------------------
show("7. import 방식 정리")
print("import math                 -> math.sqrt(4)")
print("from math import sqrt       -> sqrt(4)")
print("import math as m            -> m.sqrt(4)")
print("from math import sqrt as s  -> s(4)")
print("from math import *          -> 전부 가져오기 (이름 충돌 위험, 비추천)")
