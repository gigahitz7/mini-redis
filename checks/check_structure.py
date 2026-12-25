"""이중 연결 리스트의 양방향 순회와 최소 힙의 꺼내는 순서를 눈으로 확인한다."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from linked_list import LinkedList
from min_heap import MinHeap


def show(title, items):
    forward, backward = list(items), list(reversed(items))
    print(f"{title} 앞에서부터: {' '.join(forward)}")
    print(f"{title} 뒤에서부터: {' '.join(backward)}")
    print(f"  서로 역순인가: {forward == backward[::-1]}")


letters = LinkedList()
letters.push_back("A")
middle = letters.push_back("B")
target = letters.push_back("C")
letters.push_back("D")
show("처음", letters)
letters.remove(middle)
show("가운데 B를 지운 뒤", letters)
letters.move_to_front(target)
show("C를 맨 앞으로 옮긴 뒤", letters)

heap = MinHeap()
for priority, value in ((5, "점심"), (1, "기상"), (9, "취침"), (3, "출근"), (8, "운동")):
    heap.push(priority, value)
    print(f"넣음 ({priority}, {value}) → 맨 위 {heap.peek()}")
order = []
while len(heap):
    order.append(heap.pop())
print("꺼낸 순서:", " ".join(f"({priority}, {value})" for priority, value in order))
