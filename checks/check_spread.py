"""글자 코드를 더하기만 하는 해시와 비교해, 키가 버킷에 얼마나 고르게 퍼지는지 센다."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hash_map import hash_key


def add_codes(key):
    """비교용 나쁜 해시: 글자 코드를 모두 더한다."""
    total = 0
    for char in key:
        total += ord(char)
    return total


BUCKETS, KEYS = 2048, 1000
print(f"키 {KEYS}개(user:0 ~ user:{KEYS - 1})를 버킷 {BUCKETS}개에 넣을 때")
for title, function in (("글자 코드 더하기", add_codes), ("hash_key", hash_key)):
    counts = [0] * BUCKETS
    for number in range(KEYS):
        counts[function(f"user:{number}") % BUCKETS] += 1
    used = 0
    for count in counts:
        used += count > 0
    print(f"{title}: 쓰인 버킷 {used}개, 가장 붐비는 버킷에 키 {max(counts)}개")

for key in ("user:12", "user:21"):
    print(f"{key}: 더하기 {add_codes(key) % BUCKETS}번 버킷, hash_key {hash_key(key) % BUCKETS}번 버킷")
