"""보너스 과제 4종의 동작 확인. 실행: python3 -m bonus.demo"""

from bonus.binary_tree import (
    BinarySearchTree, draw, from_array, height, inorder, levelorder, postorder, preorder,
)
from bonus.deque import Deque
from bonus.dynamic_array import DynamicArray


def join(values):
    return " ".join(str(value) for value in values)


def demo_array():
    print("== 1. 동적 배열 ==")
    array = DynamicArray()
    before = array.capacity
    print(f"시작 칸 수 {before}")
    for number in range(1, 10):
        array.append(number * 10)
        if array.capacity != before:
            print(f"{number}번째를 넣다가 {before} → {array.capacity}칸, 지금까지 옮긴 값 {array.copies}개")
            before = array.capacity
    array[0] = 99
    print(f"array[0] = 99 → {array[0]}, 꺼내기 → {array.pop()}, 남은 개수 {len(array)}")


def demo_deque():
    print("== 2. 덱 ==")
    deque = Deque()
    for value in ("B", "C"):
        deque.push_back(value)
    deque.push_front("A")
    print("앞에 A, 뒤에 B C:", join(deque))
    print("뒤에서 빼면(스택처럼):", deque.pop_back())
    print("앞에서 빼면(큐처럼):", deque.pop_front())
    print("남은 값:", join(deque))


def demo_traversal():
    print("== 3. 순회 ==")
    heap_array = [1, 3, 8, 5, 9]
    root = from_array(heap_array)
    print("힙 배열:", join(heap_array))
    print("\n".join(draw(root)))
    print("전위:", join(preorder(root)))
    print("중위:", join(inorder(root)))
    print("후위:", join(postorder(root)))
    print("레벨:", join(levelorder(root)), "← 힙 배열과 같다")


def demo_bst():
    print("== 4. 이진 탐색 트리 ==")
    for title, values in (("섞어서 넣기", (4, 2, 6, 1, 3, 5, 7)), ("작은 값부터 넣기", (1, 2, 3, 4, 5, 6, 7))):
        tree = BinarySearchTree()
        for value in values:
            tree.insert(value)
        print(f"[{title}] {join(values)}")
        print("\n".join(draw(tree.root)))
        print(f"중위 {join(inorder(tree.root))} · 높이 {height(tree.root)} · 7 찾기 {tree.search(7)[1]}번 비교")
        if title == "섞어서 넣기":
            tree.delete(4)
            print(f"자식이 둘인 4를 지운 뒤 중위 {join(inorder(tree.root))}, 새 뿌리 {tree.root.value}")


if __name__ == "__main__":
    demo_array()
    demo_deque()
    demo_traversal()
    demo_bst()
