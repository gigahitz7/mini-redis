"""자동 테스트. 실행: python3 -m unittest"""

import os
import random
import re
import subprocess
import sys
import unittest

from bonus.binary_tree import BinarySearchTree, inorder
from bonus.dynamic_array import DynamicArray
from hash_map import HashMap
from linked_list import LinkedList
from main import Store, parse
from min_heap import MinHeap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(store, line):
    return store.execute(parse(line))


class LinkedListTest(unittest.TestCase):
    def check(self, items, expected):
        self.assertEqual(list(items), expected)
        self.assertEqual(list(reversed(items)), expected[::-1])
        self.assertEqual(len(items), len(expected))

    def test_push_pop_both_ends(self):
        items = LinkedList()
        items.push_back(2)
        items.push_front(1)
        items.push_back(3)
        self.check(items, [1, 2, 3])
        self.assertEqual((items.pop_front(), items.pop_back()), (1, 3))
        self.check(items, [2])

    def test_remove_and_move(self):
        items = LinkedList()
        nodes = [items.push_back(value) for value in "ABCD"]
        items.remove(nodes[1])
        self.check(items, ["A", "C", "D"])
        items.move_to_front(nodes[3])
        self.check(items, ["D", "A", "C"])
        items.move_to_front(nodes[3])
        self.check(items, ["D", "A", "C"])

    def test_misuse_is_reported(self):
        items = LinkedList()
        node = items.push_back(1)
        items.remove(node)
        with self.assertRaises(ValueError):
            items.remove(node)
        with self.assertRaises(ValueError):
            LinkedList().move_to_front(items.push_back(2))
        items.pop_back()
        with self.assertRaises(IndexError):
            items.pop_front()


class HashMapTest(unittest.TestCase):
    def test_overwrite_keeps_size(self):
        table = HashMap()
        self.assertTrue(table.put("a", "1"))
        self.assertFalse(table.put("a", "2"))
        self.assertEqual((table.get("a"), len(table)), ("2", 1))

    def test_resize_boundary(self):
        table = HashMap()
        for number in range(6):
            table.put(str(number), "x")
        self.assertEqual(table.bucket_count, 8)  # 6/8 = 0.75는 "초과"가 아니다
        table.put("0", "y")
        self.assertEqual(table.bucket_count, 8)
        table.put("6", "x")
        self.assertEqual(table.bucket_count, 16)

    def test_random_against_dict(self):
        """무작위 연산 5,000번을 파이썬 dict와 나란히 돌려 결과를 비교한다."""
        table, answer, rng = HashMap(), {}, random.Random(7)
        for _ in range(5000):
            key = f"키{rng.randrange(300)}"
            if rng.random() < 0.6:
                value = str(rng.random())
                self.assertEqual(table.put(key, value), key not in answer)
                answer[key] = value
            else:
                self.assertEqual(table.remove(key), answer.pop(key, None) is not None)
            self.assertEqual(len(table), len(answer))
        self.assertEqual(sorted(table.keys()), sorted(answer))
        self.assertTrue(all(table.get(key) == value for key, value in answer.items()))


class MinHeapTest(unittest.TestCase):
    def test_sorted_and_stable(self):
        heap, rng = MinHeap(), random.Random(3)
        items = [(rng.randrange(50), number) for number in range(500)]
        for priority, number in items:
            heap.push(priority, number)
        self.assertEqual([heap.pop() for _ in items], sorted(items))
        self.assertIsNone(heap.pop())
        self.assertIsNone(heap.peek())


class CommandTest(unittest.TestCase):
    def test_six_commands(self):
        store = Store()
        for line, expected in (
            ("KEYS", "(empty array)"),
            ("SET city Busan", "OK"),
            ("get city", '"Busan"'),
            ("GET none", "(nil)"),
            ("SET city Seoul", "OK"),
            ("DBSIZE", "(integer) 1"),
            ("EXISTS city", "(integer) 1"),
            ("KEYS", '1. "city"'),
            ("DEL city", "(integer) 1"),
            ("DEL city", "(integer) 0"),
            ("EXISTS city", "(integer) 0"),
            ('SET msg "hello world"', "OK"),
            ("GET msg", '"hello world"'),
            ('SET empty ""', "OK"),
            ("GET empty", '""'),
        ):
            self.assertEqual(run(store, line), expected, line)

    def test_errors_keep_typed_name(self):
        store = Store()
        self.assertEqual(run(store, "LookUp x"), "(error) ERR unknown command 'LookUp'")
        for line in ("Set a", "Set a b c", "Get", "Keys *", "Dbsize 1", "Exists", "Del a b"):
            name = line.split()[0]
            self.assertEqual(run(store, line), f"(error) ERR wrong number of arguments for '{name}' command")

    def test_session(self):
        done = subprocess.run(
            [sys.executable, "main.py"], input="SET a 1\n\nGET a\nQUIT\nGET a\n",
            capture_output=True, text=True, cwd=ROOT,
        )
        self.assertEqual(done.stdout, 'mini-redis> OK\nmini-redis> mini-redis> "1"\nmini-redis> ')
        self.assertEqual((done.returncode, done.stderr), (0, ""))


class BonusTest(unittest.TestCase):
    def test_dynamic_array(self):
        array = DynamicArray()
        for number in range(100):
            array.append(number)
        self.assertEqual((array.capacity, array[99], array.pop(), len(array)), (128, 99, 99, 99))
        with self.assertRaises(IndexError):
            array[99]

    def test_bst_random(self):
        rng = random.Random(1)
        tree, answer = BinarySearchTree(), set()
        for _ in range(2000):
            value = rng.randrange(200)
            if rng.random() < 0.5:
                self.assertEqual(tree.insert(value), value not in answer)
                answer.add(value)
            else:
                self.assertEqual(tree.delete(value), value in answer)
                answer.discard(value)
        self.assertEqual(list(inorder(tree.root)), sorted(answer))


class RuleTest(unittest.TestCase):
    def test_forbidden_builtins_are_absent(self):
        """제출 코드에 금지된 dict, set, collections, 내장 hash()가 없는지 확인한다."""
        names = ("main.py", "linked_list.py", "hash_map.py", "min_heap.py",
                 "bonus/dynamic_array.py", "bonus/deque.py", "bonus/binary_tree.py", "bonus/demo.py")
        for name in names:
            with open(os.path.join(ROOT, name), encoding="utf-8") as file:
                source = file.read()
            self.assertIsNone(re.search(r"(?<![\w.])(dict|set|hash|frozenset)\(|collections", source), name)


if __name__ == "__main__":
    unittest.main()
