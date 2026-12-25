# 자료구조 동작 확인 기록 (산출물 3)

Python 3.13, Linux에서 실행한 출력 원문입니다. 저장소 맨 위 폴더에서 같은 명령을 치면 같은 결과가 나옵니다.

## 1. 이중 연결 리스트와 최소 힙

```text
$ python3 checks/check_structure.py
처음 앞에서부터: A B C D
처음 뒤에서부터: D C B A
  서로 역순인가: True
가운데 B를 지운 뒤 앞에서부터: A C D
가운데 B를 지운 뒤 뒤에서부터: D C A
  서로 역순인가: True
C를 맨 앞으로 옮긴 뒤 앞에서부터: C A D
C를 맨 앞으로 옮긴 뒤 뒤에서부터: D A C
  서로 역순인가: True
넣음 (5, 점심) → 맨 위 (5, '점심')
넣음 (1, 기상) → 맨 위 (1, '기상')
넣음 (9, 취침) → 맨 위 (1, '기상')
넣음 (3, 출근) → 맨 위 (1, '기상')
넣음 (8, 운동) → 맨 위 (1, '기상')
꺼낸 순서: (1, 기상) (3, 출근) (5, 점심) (8, 운동) (9, 취침)
```

- 가운데 B를 지운 뒤와 C를 맨 앞으로 옮긴 뒤 모두 앞 방향과 뒤 방향이 서로 역순입니다. `next`만 고치고 `prev`를 빠뜨리면 여기서 어긋납니다.
- 우선순위 5, 1, 9, 3, 8로 넣은 쌍 5개가 1, 3, 5, 8, 9로 나왔습니다.

## 2. 충돌한 키 둘 (버킷을 넓히기 전)

```text
$ python3 checks/check_collision.py
city   해시  230984838 → 버킷 6
river  해시 1180733809 → 버킷 1
port   해시 2078566722 → 버킷 2
color  해시 1031692070 → 버킷 6
fruit  해시 3614066427 → 버킷 3
버킷 8 · 저장 5개 · 로드 팩터 0.625 (아직 넓히지 않음)
충돌: city 와 color 는 둘 다 버킷 6
GET city → CITY
GET color → COLOR
city 삭제 → True
GET city → None
GET color → COLOR
```

`city`와 `color`는 해시값이 다르지만 8로 나눈 나머지가 둘 다 6입니다. 같은 버킷의 리스트에 나란히 들어가 있어 둘 다 조회되고, `city`를 지워도 `color`는 남습니다.

## 3. 버킷 넓히기

```text
$ python3 checks/check_resize.py
넓히기 전: 버킷 8 · 저장 6개 · 로드 팩터 0.750
key3의 버킷: 7
일곱째를 넣으면 7 / 8 = 0.875 > 0.75
넓힌 뒤: 버킷 16 · 저장 7개 · 로드 팩터 0.438
key3의 버킷: 7
  GET key1 → 1
  GET key2 → 2
  GET key3 → 3
  GET key4 → 4
  GET key5 → 5
  GET key6 → 6
  GET key7 → 7
조회 확인 7 / 7
```

6개일 때는 0.750이라 "초과"가 아니므로 넓히지 않고, 일곱째를 저장한 뒤 0.875가 되어 16개로 넓혔습니다.

값을 잃지 않는 이유는 `_resize`의 순서에 있습니다. 새 배열을 다 채운 **다음에** `self._buckets`를 바꿉니다. 옛 배열은 그때까지 그대로 있습니다. 키를 같은 번호에 복사하지 않고 `해시 % 새 버킷 수`로 번호를 다시 계산하는 것도 필수입니다. 그러지 않으면 조회할 때 다른 버킷을 보게 됩니다.

## 4. 키가 늘면 조회가 느려지는가

```text
$ python3 checks/check_cost.py
키 수      넓히는 해시맵            버킷 8개로 고정
   100   평균 1.19번 (버킷   256)   평균 6.8번
  1000   평균 1.28번 (버킷  2048)   평균 63.0번
 10000   평균 1.32번 (버킷 16384)   평균 625.6번
```

키가 100배가 되어도 넓히는 해시맵은 한 번 찾을 때 평균 1.3번쯤 비교합니다. 버킷을 8개로 묶어 두면 비교 횟수가 키 수에 비례해 늘어납니다. 미션 첫머리의 "키가 많아지면서 다시 느려졌다"가 이 오른쪽 열입니다.

## 5. 해시 함수를 이렇게 설계한 이유

`hash_map.py`의 `hash_key`는 FNV-1a에 마무리 섞기를 한 번 더한 함수입니다.

| 고려한 방법 | 문제 | 선택 |
|---|---|---|
| 글자 코드를 모두 더하기 | `ab`와 `ba`처럼 글자가 같으면 무조건 충돌 | 쓰지 않음 |
| 바이트마다 XOR 후 곱하기 (FNV-1a) | 순서가 다르면 값이 달라짐. 코드도 두 줄 | 사용 |
| 위쪽 16비트를 아래로 섞기 | 버킷 수가 8, 16, 32…라서 나머지는 아래쪽 비트만 봄. 섞지 않으면 위쪽 비트가 버려짐 | 추가 |

- 한글 키도 받기 위해 글자가 아니라 UTF-8 바이트를 하나씩 처리합니다.
- 파이썬 정수는 끝없이 커지므로 `& 0xFFFFFFFF`로 32비트에 묶습니다.

**한계:** 계산식이 공개되어 있어, 누군가 일부러 한 버킷에 몰리는 키를 만들 수 있습니다. 실제 Redis는 비밀 값을 섞는 SipHash로 이를 어렵게 합니다.

## 6. 버킷 안을 이중 연결 리스트로 만든 이유

- 충돌한 키를 지울 때 노드만 떼면 되고, 뒤의 항목을 당기지 않습니다.
- 요구사항 1에서 만든 `LinkedList`를 그대로 다시 씁니다.
- 대신 노드마다 연결 정보 두 개를 더 저장하므로 메모리를 더 씁니다.

## 7. 연산별 시간 복잡도

n은 키 수, m은 버킷 수입니다. 키 하나의 길이는 짧다고 보고 뺐습니다.

| 연산 | 평균 | 최악 | 이유 |
|---|---|---|---|
| 저장 (SET) | O(1) | O(n) | 번호 계산 후 버킷 하나만 확인. 모두 한 버킷에 몰리거나 넓히는 순간은 O(n) |
| 조회 (GET, EXISTS) | O(1) | O(n) | 로드 팩터가 0.75 이하라 버킷당 평균 1개 미만 |
| 삭제 (DEL) | O(1) | O(n) | 찾는 비용이 전부. 떼어 내기는 O(1) |
| 버킷 확장 | O(n) | O(n) | 모든 키를 옮김. 2배씩 넓히므로 저장 한 번당으로 나누면 평균 O(1) |
| 모든 키 조회 (KEYS) | O(n + m) | O(n + m) | 빈 버킷까지 전부 훑음 |
| 키 개수 (DBSIZE) | O(1) | O(1) | 개수를 따로 세어 둠 |

## 8. 자동 테스트

```text
$ python3 -m unittest -v 2>&1 | sed -E 's/ in [0-9.]+s//'
test_bst_random (tests.test_mini_redis.BonusTest.test_bst_random) ... ok
test_dynamic_array (tests.test_mini_redis.BonusTest.test_dynamic_array) ... ok
test_errors_keep_typed_name (tests.test_mini_redis.CommandTest.test_errors_keep_typed_name) ... ok
test_session (tests.test_mini_redis.CommandTest.test_session) ... ok
test_six_commands (tests.test_mini_redis.CommandTest.test_six_commands) ... ok
test_overwrite_keeps_size (tests.test_mini_redis.HashMapTest.test_overwrite_keeps_size) ... ok
test_random_against_dict (tests.test_mini_redis.HashMapTest.test_random_against_dict)
무작위 연산 5,000번을 파이썬 dict와 나란히 돌려 결과를 비교한다. ... ok
test_resize_boundary (tests.test_mini_redis.HashMapTest.test_resize_boundary) ... ok
test_misuse_is_reported (tests.test_mini_redis.LinkedListTest.test_misuse_is_reported) ... ok
test_push_pop_both_ends (tests.test_mini_redis.LinkedListTest.test_push_pop_both_ends) ... ok
test_remove_and_move (tests.test_mini_redis.LinkedListTest.test_remove_and_move) ... ok
test_sorted_and_stable (tests.test_mini_redis.MinHeapTest.test_sorted_and_stable) ... ok
test_forbidden_builtins_are_absent (tests.test_mini_redis.RuleTest.test_forbidden_builtins_are_absent)
제출 코드에 금지된 dict, set, collections, 내장 hash()가 없는지 확인한다. ... ok

----------------------------------------------------------------------
Ran 13 tests

OK
```

`test_random_against_dict`는 무작위 저장·삭제 5,000번을 파이썬 `dict`와 나란히 실행해 결과가 같은지 봅니다. `dict`는 정답을 비교하는 테스트에서만 쓰고 제출 코드에는 없습니다. `test_forbidden_builtins_are_absent`가 이를 확인합니다.

## 9. AI의 도움을 받은 부분

코드, 테스트, 이 문서의 초안을 AI(Claude)와 함께 작성했고, 실행 결과는 모두 실제로 실행해 얻은 출력입니다.
