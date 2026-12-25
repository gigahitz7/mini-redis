"""키가 늘어도 조회 비용이 그대로인지, 넓히지 않으면 어떻게 되는지 비교 횟수로 센다."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import hash_map
from hash_map import HashMap


def average_comparisons(table, count):
    """모든 키를 한 번씩 찾을 때 버킷 안에서 비교한 횟수의 평균.

    버킷에 든 k개를 각각 찾으면 1 + 2 + ... + k번 비교한다.
    """
    total = 0
    for index in range(table.bucket_count):
        length = len(table._buckets[index])
        total += length * (length + 1) // 2
    return total / count


def build(count):
    table = HashMap()
    for number in range(count):
        table.put(f"user:{number}", "x")
    return table


print("키 수      넓히는 해시맵            버킷 8개로 고정")
limit = hash_map.MAX_LOAD_FACTOR
for count in (100, 1000, 10000):
    hash_map.MAX_LOAD_FACTOR = limit
    growing = build(count)
    hash_map.MAX_LOAD_FACTOR = float("inf")  # 실험용: 넓히기를 끈다
    fixed = build(count)
    print(
        f"{count:>6}   평균 {average_comparisons(growing, count):.2f}번 (버킷 {growing.bucket_count:>5})"
        f"   평균 {average_comparisons(fixed, count):.1f}번"
    )
hash_map.MAX_LOAD_FACTOR = limit
