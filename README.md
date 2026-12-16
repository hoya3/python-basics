# Python 기초 실습

파이썬 기본 문법을 주제별로 하나씩 실행해 보며 익히는 예제 모음입니다.
모든 파일에 한국어 주석이 달려 있어서, 코드를 위에서부터 읽으면서 실행 결과와 비교하면 됩니다.

- Python 3.13에서 확인했습니다.
- 표준 라이브러리만 씁니다. 따로 설치할 패키지가 없습니다.

## 파일 구성

```
basics/
├── 01_collections.py      # 리스트 / 튜플 / 셋 / 딕셔너리
├── 02_functions.py        # 함수
├── 03_modules.py          # 표준 모듈 사용법
├── my_calc.py             # 직접 만든 모듈
├── 04_use_my_module.py    # 직접 만든 모듈·패키지 불러 쓰기
├── mypkg/                 # 패키지 예제
│   ├── __init__.py
│   └── greeting.py
└── 05_file_io.py          # 파일 입출력
```

## 실행 방법

`basics` 폴더에서 실행합니다.

```powershell
# PowerShell
python .\01_collections.py
```

```bash
# WSL (bash)
python3 01_collections.py
```

## 주제별 정리

### 1. 자료형 4가지 — `01_collections.py`

| 자료형 | 기호 | 순서 | 수정 | 중복 | 언제 쓰나 |
|---|---|---|---|---|---|
| `list` | `[ ]` | O | O | O | 순서대로 모아 두고 자주 바꿀 때 |
| `tuple` | `( )` | O | X | O | 바뀌면 안 되는 묶음 (좌표 등) |
| `set` | `{ }` | X | O | X | 중복 제거, 포함 여부 확인, 집합 연산 |
| `dict` | `{k: v}` | O | O | 키는 X | 이름(키)으로 값을 찾을 때 |

자주 틀리는 부분
- 값이 1개인 튜플은 쉼표가 필요합니다: `(5,)`
- `{}`는 빈 딕셔너리입니다. 빈 셋은 `set()`으로 만듭니다.
- 딕셔너리에 없는 키를 `d["x"]`로 꺼내면 에러가 납니다. `d.get("x", 기본값)`을 쓰면 에러가 나지 않습니다.

### 2. 함수 — `02_functions.py`

| 개념 | 예시 |
|---|---|
| 정의와 반환 | `def add(a, b): return a + b` |
| 기본값 매개변수 | `def greet(name, greeting="안녕")` |
| 키워드 인자 | `greet(greeting="hi", name="철수")` |
| 가변 인자 | `*args` → 튜플, `**kwargs` → 딕셔너리 |
| 지역 / 전역 변수 | 함수 안 변수는 함수 안에서만 존재, `global`로 전역 수정 |
| docstring, 타입 힌트 | `def bmi(w: float) -> float: """설명"""` |
| lambda | `sorted(data, key=lambda s: s[1])` |
| 재귀 | 종료 조건이 꼭 필요 |

### 3. 모듈 사용 — `03_modules.py`

```python
import math                  # math.sqrt(4)
from math import sqrt        # sqrt(4)
import math as m             # m.sqrt(4)
from math import sqrt as s   # s(4)
```

예제에서 쓰는 표준 모듈: `math`, `random`, `datetime`, `collections`, `os`, `sys`, `time`, `json`

### 4. 모듈 만들어 쓰기 — `my_calc.py`, `04_use_my_module.py`, `mypkg/`

- **모듈**은 `.py` 파일 하나입니다. 파일 이름이 곧 모듈 이름입니다 (`my_calc.py` → `import my_calc`).
- **패키지**는 모듈을 모아 둔 폴더입니다 (`from mypkg import greeting`).
- `if __name__ == "__main__":` 블록은 파일을 직접 실행할 때만 동작하고, import할 때는 동작하지 않습니다.
- 모듈 파일 이름은 숫자로 시작하면 안 됩니다. `random.py`처럼 표준 모듈과 같은 이름도 피해야 합니다.

### 5. 파일 입출력 — `05_file_io.py`

| 모드 | 의미 | 파일이 없으면 | 파일이 있으면 |
|---|---|---|---|
| `r` | 읽기 | 에러 | 처음부터 읽음 |
| `w` | 쓰기 | 새로 만듦 | 내용을 지우고 씀 |
| `a` | 이어쓰기 | 새로 만듦 | 맨 뒤에 덧붙임 |
| `x` | 새 파일 전용 | 새로 만듦 | 에러 |
| `b` | 바이너리 (`rb`, `wb`) | 이미지, pickle 등 | |

다루는 방법
1. `open()` / `close()` 기본
2. `with` 문으로 자동으로 닫기 (권장)
3. 읽기 4가지: `read()`, `readline()`, `readlines()`, `for line in f`
4. 이어쓰기 `a` 모드, `print(..., file=f)`
5. `FileNotFoundError` 예외 처리, 파일 존재 확인
6. `pathlib`: `write_text()` / `read_text()` / `glob()`
7. CSV: `csv.writer`, `csv.reader`, `csv.DictReader`
8. JSON: `json.dump` / `json.load`
9. pickle: 파이썬 객체를 바이너리로 저장
10. 바이너리 파일 복사
11. 키보드 입력 `input()`

> 한글이 깨지지 않도록 텍스트 파일은 `encoding="utf-8"`을 적어 줍니다. Windows 기본 인코딩은 cp949입니다.
> 실행하면 `data/` 폴더에 결과 파일이 만들어집니다. 이 폴더는 Git에 올리지 않습니다.
