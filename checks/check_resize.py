"""로드 팩터 0.75를 넘는 순간 버킷이 2배가 되고 모든 키가 살아 있는지 본다."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hash_map import HashMap


def status(table):
    return f"버킷 {table.bucket_count} · 저장 {len(table)}개 · 로드 팩터 {table.load_factor:.3f}"


table = HashMap()
for number in range(1, 7):
    table.put(f"key{number}", str(number))
print("넓히기 전:", status(table))
print("key3의 버킷:", table.bucket_index("key3"))
print(f"일곱째를 넣으면 7 / {table.bucket_count} = {7 / table.bucket_count:.3f} > 0.75")
table.put("key7", "7")
print("넓힌 뒤:", status(table))
print("key3의 버킷:", table.bucket_index("key3"))

found = 0
for number in range(1, 8):
    value = table.get(f"key{number}")
    print(f"  GET key{number} → {value}")
    found += value == str(number)
print(f"조회 확인 {found} / {len(table)}")
