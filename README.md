# mini-redis

파이썬 `dict` 없이 해시맵, 이중 연결 리스트, 최소 힙을 직접 만들고, 그 위에 키-값 명령어 6종을 올린 명령행 저장소입니다. 외부 라이브러리는 쓰지 않습니다.

## 실행

Python 3.10 이상이면 설치할 것이 없습니다.

```bash
python3 main.py                      # 저장소 실행
python3 -m unittest                  # 자동 테스트 13개
python3 checks/check_structure.py    # 리스트와 힙 확인
python3 checks/check_collision.py    # 충돌 확인
python3 checks/check_resize.py       # 버킷 넓히기 확인
python3 checks/check_cost.py         # 키 수에 따른 조회 비용
python3 -m bonus.demo                # 보너스 과제
```

## 명령어

| 명령어 | 결과 |
|---|---|
| `SET key value` | `OK`. 같은 키는 값만 바뀜 |
| `GET key` | `"값"`, 없으면 `(nil)` |
| `DEL key` | `(integer) 1`, 없으면 `(integer) 0` |
| `EXISTS key` | `(integer) 1` 또는 `(integer) 0` |
| `DBSIZE` | `(integer) 키 개수` |
| `KEYS` | `번호. "키"`, 없으면 `(empty array)` |
| `exit`, `quit` | 종료 |

명령어는 대소문자를 구분하지 않습니다. 공백이 있는 값은 큰따옴표로 감쌉니다. 값 안에 큰따옴표를 넣으려면 `\"`로 적습니다.

## 구조

```mermaid
flowchart LR
  A["main.py<br>입력 나누기 · 명령어 6종"] --> B["hash_map.py<br>버킷 배열"]
  B --> C["linked_list.py<br>버킷 하나 = 리스트 하나"]
  D["min_heap.py<br>독립 모듈"]
```

| 파일 | 역할 |
|---|---|
| `linked_list.py` | `LinkedList`. 보초 노드를 둔 이중 연결 리스트 |
| `hash_map.py` | `HashMap`. 해시 함수, 체이닝, 버킷 2배 넓히기 |
| `min_heap.py` | `MinHeap`. 배열로 표현한 완전 이진 트리 |
| `main.py` | 입력 파싱, 명령어, 오류 출력 |

최소 힙은 이번 명령어에는 쓰이지 않습니다. 다음 단계에서 만료 시간이 가장 빠른 키를 찾을 때 씁니다.

## 설계에서 고른 것

- **보초 노드:** 리스트 양 끝에 값 없는 노드를 둬서 "맨 앞일 때", "비었을 때" 분기를 없앴습니다.
- **노드의 `owner`:** 이미 지운 노드를 또 지우면 연결이 조용히 망가집니다. 소속을 기록해 바로 `ValueError`를 냅니다.
- **힙의 순번:** 우선순위가 같으면 먼저 넣은 것이 먼저 나옵니다.
- **명령어 분기를 `if`로:** 제약에 따라 `dict` 표를 쓰지 않았습니다.
- **인자 검사는 한 곳에서:** 명령어마다 필요한 인자 수를 정해 두고 `execute`가 한 번에 검사하므로 오류 문구가 어긋나지 않습니다.

파일을 나눈 이유는 한 파일에 모두 쓰면 리스트 하나를 고치거나 다시 쓰려 해도 전체를 건드려야 하기 때문입니다. 나누면 따로 고치고, 따로 시험하고, 다음 미션에서 그대로 가져다 쓸 수 있습니다. 장단점 비교는 [설계 설명](docs/design.md) 1번에 있습니다.

네 파일 모두 `dict`, `set`, `collections`, 내장 `hash()`를 쓰지 않습니다. 진입점은 `main.py` 하나입니다.

## 문서

- [설계 설명](docs/design.md): 파일 분리, 해시 함수, 충돌, 넓히기, 리스트 연결, 오류 처리 단계
- [실행 화면](docs/run.md): 명령어 6종과 오류 2종
- [자료구조 동작 확인 기록](docs/verification.md): 순회, 충돌, 넓히기, 힙, 해시 함수 설계 이유, 시간 복잡도
- [보너스 과제](docs/bonus.md): 동적 배열, 덱, 트리 순회, 이진 탐색 트리
