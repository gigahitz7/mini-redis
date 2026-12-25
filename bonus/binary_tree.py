"""이진 트리 순회와 이진 탐색 트리."""

from bonus.deque import Deque


class TreeNode:
    __slots__ = ("value", "left", "right")

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def from_array(values, index=0):
    """힙과 같은 규칙(자식은 2i+1, 2i+2)으로 배열을 완전 이진 트리로 바꾼다."""
    if index >= len(values):
        return None
    return TreeNode(values[index], from_array(values, 2 * index + 1), from_array(values, 2 * index + 2))


def preorder(node):
    """전위: 나 → 왼쪽 → 오른쪽"""
    if node:
        yield node.value
        yield from preorder(node.left)
        yield from preorder(node.right)


def inorder(node):
    """중위: 왼쪽 → 나 → 오른쪽"""
    if node:
        yield from inorder(node.left)
        yield node.value
        yield from inorder(node.right)


def postorder(node):
    """후위: 왼쪽 → 오른쪽 → 나"""
    if node:
        yield from postorder(node.left)
        yield from postorder(node.right)
        yield node.value


def levelorder(node):
    """레벨: 위층부터 왼쪽에서 오른쪽으로. 덱을 큐로 쓴다."""
    waiting = Deque()
    if node:
        waiting.push_back(node)
    while len(waiting):
        current = waiting.pop_front()
        yield current.value
        if current.left:
            waiting.push_back(current.left)
        if current.right:
            waiting.push_back(current.right)


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


class BinarySearchTree:
    """왼쪽은 작은 값, 오른쪽은 큰 값. 삽입·탐색·삭제가 O(높이)."""

    def __init__(self):
        self.root = None

    def insert(self, value):
        """값을 넣는다. 이미 있으면 False."""
        if self.root is None:
            self.root = TreeNode(value)
            return True
        node = self.root
        while True:
            if value == node.value:
                return False
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, TreeNode(value))
                return True
            node = child

    def search(self, value):
        """(찾았는지, 비교한 노드 수)를 돌려준다."""
        node, steps = self.root, 0
        while node is not None:
            steps += 1
            if value == node.value:
                return True, steps
            node = node.left if value < node.value else node.right
        return False, steps

    def delete(self, value):
        """값을 지운다. 자식이 둘이면 오른쪽에서 가장 작은 값으로 자리를 채운다."""
        self.root, removed = self._delete(self.root, value)
        return removed

    def _delete(self, node, value):
        if node is None:
            return None, False
        if value < node.value:
            node.left, removed = self._delete(node.left, value)
            return node, removed
        if value > node.value:
            node.right, removed = self._delete(node.right, value)
            return node, removed
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.value = successor.value
        node.right, _ = self._delete(node.right, successor.value)
        return node, True


def draw(node, depth=0):
    """트리를 왼쪽으로 눕혀 그린다. 위가 오른쪽 자식, 아래가 왼쪽 자식이다."""
    if node is None:
        return
    yield from draw(node.right, depth + 1)
    yield "    " * depth + str(node.value)
    yield from draw(node.left, depth + 1)
