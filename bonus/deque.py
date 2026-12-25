"""이중 연결 리스트로 만든 덱. 양쪽 끝에서 넣고 뺀다."""

from linked_list import LinkedList


class Deque:
    """앞뒤 넣기·빼기가 모두 O(1)인 덱.

    push_back + pop_back만 쓰면 스택, push_back + pop_front만 쓰면 큐가 된다.
    """

    def __init__(self):
        self._items = LinkedList()

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def push_front(self, value):
        self._items.push_front(value)

    def push_back(self, value):
        self._items.push_back(value)

    def pop_front(self):
        return self._items.pop_front()

    def pop_back(self):
        return self._items.pop_back()
