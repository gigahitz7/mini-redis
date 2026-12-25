"""버킷을 넓히기 전에 같은 버킷에 떨어지는 키 둘을 찾고 둘 다 조회되는지 본다."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hash_map import HashMap, hash_key


def find_pair(table, words):
    """같은 버킷에 떨어지는 첫 번째 두 단어를 찾는다."""
    for left in range(len(words)):
        for right in range(left + 1, len(words)):
            if table.bucket_index(words[left]) == table.bucket_index(words[right]):
                return words[left], words[right]
    return None


table = HashMap()
words = ["city", "river", "port", "color", "fruit"]
for word in words:
    table.put(word, word.upper())
    print(f"{word:<6} 해시 {hash_key(word):>10} → 버킷 {table.bucket_index(word)}")
print(f"버킷 {table.bucket_count} · 저장 {len(table)}개 · 로드 팩터 {table.load_factor:.3f} (아직 넓히지 않음)")

first, second = find_pair(table, words)
print(f"충돌: {first} 와 {second} 는 둘 다 버킷 {table.bucket_index(first)}")
print(f"GET {first} → {table.get(first)}")
print(f"GET {second} → {table.get(second)}")
print(f"{first} 삭제 → {table.remove(first)}")
print(f"GET {first} → {table.get(first)}")
print(f"GET {second} → {table.get(second)}")
