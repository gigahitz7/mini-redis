"""동적 배열. 꽉 차면 2배 크기의 새 배열로 옮긴다."""


class DynamicArray:
    """끝에 더하기 평균 O(1), 위치로 읽고 쓰기 O(1)인 배열."""

    def __init__(self):
        self._slots = [None] * 2
        self._size = 0
        self.copies = 0  # 넓히면서 옮긴 횟수(비용을 눈으로 보기 위한 기록)

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return len(self._slots)

    def append(self, value):
        """끝에 더한다. 칸이 없으면 먼저 넓힌다."""
        if self._size == len(self._slots):
            self._grow()
        self._slots[self._size] = value
        self._size += 1

    def pop(self):
        """끝 값을 꺼낸다. 비어 있으면 IndexError."""
        if self._size == 0:
            raise IndexError("pop from empty array")
        self._size -= 1
        value = self._slots[self._size]
        self._slots[self._size] = None  # 꺼낸 값을 계속 붙잡지 않는다
        return value

    def __getitem__(self, index):
        return self._slots[self._check(index)]

    def __setitem__(self, index, value):
        self._slots[self._check(index)] = value

    def _check(self, index):
        if not 0 <= index < self._size:
            raise IndexError(f"index {index} out of range")
        return index

    def _grow(self):
        """2배 크기의 새 배열을 만들고 값을 하나씩 옮긴다. O(n)"""
        bigger = [None] * (len(self._slots) * 2)
        for index in range(self._size):
            bigger[index] = self._slots[index]
            self.copies += 1
        self._slots = bigger
