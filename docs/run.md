# 실행 화면 (산출물 2)

Python 3.13, Linux에서 `python3 main.py`를 실행해 얻은 출력 원문입니다. 제목마다 프로그램을 새로 실행했습니다.

## 명령어 6종

```text
$ python3 main.py
mini-redis> KEYS
(empty array)
mini-redis> SET city Busan
OK
mini-redis> GET city
"Busan"
mini-redis> SET river Nakdong
OK
mini-redis> SET port Gadeok
OK
mini-redis> DBSIZE
(integer) 3
mini-redis> KEYS
1. "river"
2. "port"
3. "city"
mini-redis> EXISTS city
(integer) 1
mini-redis> EXISTS town
(integer) 0
mini-redis> GET town
(nil)
mini-redis> SET city Seoul
OK
mini-redis> GET city
"Seoul"
mini-redis> DBSIZE
(integer) 3
mini-redis> DEL port
(integer) 1
mini-redis> DEL port
(integer) 0
mini-redis> KEYS
1. "river"
2. "city"
mini-redis> exit
```

- `SET city Seoul`로 같은 키를 다시 저장해도 `DBSIZE`는 3 그대로입니다. 값만 바뀝니다.
- 없는 키를 지우면 `(integer) 0`, 있는 키를 지우면 `(integer) 1`입니다.
- `KEYS`의 순서는 저장 순서가 아니라 버킷 번호 순서입니다.

## 대소문자와 공백이 있는 값

```text
$ python3 main.py
mini-redis> set greeting "hello mini redis"
OK
mini-redis> Get greeting
"hello mini redis"
mini-redis> quit
```

## 오류 2종

```text
$ python3 main.py
mini-redis> LOOKUP
(error) ERR unknown command 'LOOKUP'
mini-redis> LookUp city
(error) ERR unknown command 'LookUp'
mini-redis> GET
(error) ERR wrong number of arguments for 'GET' command
mini-redis> Set city
(error) ERR wrong number of arguments for 'Set' command
mini-redis> KEYS *
(error) ERR wrong number of arguments for 'KEYS' command
mini-redis> DBSIZE now
(error) ERR wrong number of arguments for 'DBSIZE' command
mini-redis> exit
```

오류 안의 이름은 입력한 대소문자 그대로 나옵니다(`LookUp`, `Set`).
