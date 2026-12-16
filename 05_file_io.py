# ============================================================
# 05. 여러 가지 파일 입출력
# ------------------------------------------------------------
# open(파일경로, 모드, encoding="utf-8")
#
#   모드 | 의미                          | 파일이 없으면 | 파일이 있으면
#   -----|-------------------------------|---------------|----------------
#   "r"  | 읽기 (기본값)                 | 에러          | 처음부터 읽음
#   "w"  | 쓰기                          | 새로 만듦     | 내용 싹 지우고 씀
#   "a"  | 이어쓰기 (append)             | 새로 만듦     | 맨 뒤에 덧붙임
#   "x"  | 새 파일 만들기 전용           | 새로 만듦     | 에러
#   "b"  | 바이너리 (rb, wb 처럼 조합)   | 이미지, pickle 등 글자가 아닌 데이터
#
# 한글이 깨지지 않도록 텍스트 파일은 항상 encoding="utf-8" 을 적어 주자.
# (Windows 기본 인코딩은 cp949 라서 생략하면 깨질 수 있다)
#
# 결과 파일은 이 스크립트 옆의 data/ 폴더에 만들어진다.
# ============================================================

import os
import csv
import json
import pickle
from pathlib import Path


def show(title):
    print(f"\n===== {title} =====")


# 이 파일이 있는 폴더 기준으로 data 폴더 경로를 만든다
# (어느 위치에서 실행해도 같은 곳에 저장되도록)
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"            # Path 는 / 로 경로를 이어 붙인다
DATA_DIR.mkdir(exist_ok=True)           # 폴더가 없으면 만들고, 있으면 그냥 넘어감


# ------------------------------------------------------------
# 1. 기본 방식: open() -> 작업 -> close()
# ------------------------------------------------------------
show("1. open / close 기본")

path1 = DATA_DIR / "basic.txt"

f = open(path1, "w", encoding="utf-8")  # 쓰기 모드로 열기
f.write("첫 번째 줄\n")                  # write 는 줄바꿈을 자동으로 넣지 않는다 -> \n 직접
f.write("두 번째 줄\n")
f.close()                               # 반드시 닫아야 내용이 저장된다

f = open(path1, "r", encoding="utf-8")
print(f.read())
f.close()
# 단점: 중간에 에러가 나면 close() 를 못 할 수 있다 -> 그래서 with 를 쓴다


# ------------------------------------------------------------
# 2. with 문: 블록이 끝나면 자동으로 close (권장 방식)
# ------------------------------------------------------------
show("2. with 문 (자동 close)")

path2 = DATA_DIR / "with.txt"

with open(path2, "w", encoding="utf-8") as f:
    f.write("with 를 쓰면\n")
    f.write("close 를 안 써도 된다\n")
# 여기서 이미 파일이 닫혀 있다
print("닫혔나?", f.closed)               # True


# ------------------------------------------------------------
# 3. 여러 가지 읽기 방법
# ------------------------------------------------------------
show("3. 읽기: read / readline / readlines / for")

path3 = DATA_DIR / "fruits.txt"
with open(path3, "w", encoding="utf-8") as f:
    f.writelines(["사과\n", "바나나\n", "딸기\n"])   # 리스트를 한 번에 쓰기

# (1) read(): 전체를 문자열 하나로
with open(path3, "r", encoding="utf-8") as f:
    print("read()      ->", repr(f.read()))

# (2) readline(): 한 줄씩 (호출할 때마다 다음 줄)
with open(path3, "r", encoding="utf-8") as f:
    print("readline()  ->", repr(f.readline()))
    print("readline()  ->", repr(f.readline()))

# (3) readlines(): 모든 줄을 리스트로
with open(path3, "r", encoding="utf-8") as f:
    print("readlines() ->", f.readlines())

# (4) for 문: 한 줄씩 순회 (큰 파일에 가장 좋음, 메모리 절약)
with open(path3, "r", encoding="utf-8") as f:
    for line in f:
        print("for line    ->", line.strip())   # strip(): 끝의 \n 제거


# ------------------------------------------------------------
# 4. 이어쓰기 "a" 와 print(file=)
# ------------------------------------------------------------
show("4. 이어쓰기 (a 모드)")

log_path = DATA_DIR / "log.txt"
with open(log_path, "w", encoding="utf-8") as f:    # 처음엔 w 로 초기화
    f.write("[시작]\n")

for i in range(1, 4):
    with open(log_path, "a", encoding="utf-8") as f:  # a: 기존 내용 뒤에 붙임
        print(f"{i}번째 기록", file=f)                # print 로도 파일에 쓸 수 있다 (\n 자동)

with open(log_path, "r", encoding="utf-8") as f:
    print(f.read())


# ------------------------------------------------------------
# 5. 파일 존재 확인 & 예외 처리
# ------------------------------------------------------------
show("5. 없는 파일 읽기 / 존재 확인")

missing = DATA_DIR / "no_such_file.txt"
print("존재하나? (os.path)  :", os.path.exists(missing))
print("존재하나? (pathlib)  :", missing.exists())

try:
    with open(missing, "r", encoding="utf-8") as f:
        f.read()
except FileNotFoundError as e:
    print("에러 처리됨:", type(e).__name__)


# ------------------------------------------------------------
# 6. pathlib 으로 간단하게 읽고 쓰기
# ------------------------------------------------------------
show("6. pathlib: write_text / read_text")

memo = DATA_DIR / "memo.txt"
memo.write_text("pathlib 은 한 줄로\n파일을 읽고 쓸 수 있다", encoding="utf-8")
print(memo.read_text(encoding="utf-8"))
print("파일 이름:", memo.name, "/ 확장자:", memo.suffix, "/ 크기:", memo.stat().st_size, "bytes")

# data 폴더 안의 .txt 파일 목록
print("txt 파일들:", sorted(p.name for p in DATA_DIR.glob("*.txt")))


# ------------------------------------------------------------
# 7. CSV 파일 (엑셀에서 열 수 있는 표 형식)
# ------------------------------------------------------------
show("7. CSV 읽기/쓰기")

csv_path = DATA_DIR / "scores.csv"
rows = [
    ["이름", "국어", "수학"],
    ["철수", 90, 80],
    ["영희", 85, 95],
]

# newline="" : Windows 에서 줄 사이에 빈 줄이 생기는 것을 막는다
# utf-8-sig  : 엑셀에서 열었을 때 한글이 안 깨지게 해 준다
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# 리스트로 읽기
with open(csv_path, "r", encoding="utf-8-sig") as f:
    for row in csv.reader(f):
        print("reader     ->", row)           # 값은 모두 문자열로 읽힌다

# 딕셔너리로 읽기 (첫 줄이 키가 된다)
with open(csv_path, "r", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        avg = (int(row["국어"]) + int(row["수학"])) / 2
        print(f"DictReader -> {row['이름']} 평균 {avg}")


# ------------------------------------------------------------
# 8. JSON 파일 (dict/list 를 그대로 저장, 웹/API 에서 표준)
# ------------------------------------------------------------
show("8. JSON 읽기/쓰기")

json_path = DATA_DIR / "user.json"
user = {"name": "홍길동", "age": 20, "skills": ["Python", "SQL"]}

with open(json_path, "w", encoding="utf-8") as f:
    # ensure_ascii=False : 한글을 \uXXXX 로 바꾸지 않음
    # indent=2           : 보기 좋게 들여쓰기
    json.dump(user, f, ensure_ascii=False, indent=2)

with open(json_path, "r", encoding="utf-8") as f:
    loaded = json.load(f)

print("불러온 데이터:", loaded)
print("타입:", type(loaded), "/ skills[0]:", loaded["skills"][0])
# dump/load  : 파일과 주고받기
# dumps/loads: 문자열과 주고받기 (s = string)


# ------------------------------------------------------------
# 9. pickle (파이썬 객체를 통째로 바이너리 저장)
# ------------------------------------------------------------
show("9. pickle (바이너리)")

pkl_path = DATA_DIR / "data.pkl"
obj = {"set": {1, 2, 3}, "tuple": (1, "a")}    # set/tuple 은 JSON 으로는 저장 불가

with open(pkl_path, "wb") as f:                # wb: 바이너리 쓰기 (encoding 안 씀)
    pickle.dump(obj, f)

with open(pkl_path, "rb") as f:                # rb: 바이너리 읽기
    restored = pickle.load(f)

print("복원:", restored, "/ set 타입 유지:", type(restored["set"]))
# 주의: 남이 준 pickle 파일은 열지 말 것 (악성 코드가 실행될 수 있음)


# ------------------------------------------------------------
# 10. 바이너리 파일 복사 (이미지, 음악 등)
# ------------------------------------------------------------
show("10. 바이너리 복사")

src = pkl_path
dst = DATA_DIR / "data_copy.pkl"
with open(src, "rb") as fin, open(dst, "wb") as fout:   # with 하나에 파일 두 개
    while chunk := fin.read(1024):     # 1024바이트씩 읽기 (빈 값이 나오면 끝)
        fout.write(chunk)
print(f"{src.name} -> {dst.name} 복사 완료 ({dst.stat().st_size} bytes)")


# ------------------------------------------------------------
# 11. 표준 입력 (키보드) - 실행해 보고 싶으면 주석을 풀자
# ------------------------------------------------------------
show("11. 키보드 입력 input()")
print("input() 은 항상 문자열을 돌려준다 -> 숫자는 int() 로 변환")
# name = input("이름을 입력하세요: ")
# age = int(input("나이를 입력하세요: "))
# print(f"{name}님은 내년에 {age + 1}살")

print(f"\n생성된 파일은 {DATA_DIR} 에서 확인하세요.")
