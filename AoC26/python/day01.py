import common as c
from collections import Counter
import math
import unittest


def _read_input(data: str):
    result = []
    with c.open_file(data) as f:
        for line in f:
            result.append(int(line))
    return result


def _answer1(input) -> int:
    # List of (value, count) tuples for the top 3
    top_three_pairs = Counter(input).most_common(3)
    # Multiply only the integer values (first item of each tuple)
    values_product = math.prod(val for val, _ in top_three_pairs)
    return values_product


def _answer2(input) -> int:  # similarity score
    # List of (value, count) tuples for the less common 3
    less_common_three_pairs = Counter(input).most_common()[:-4:-1]
    # Multiply only the integer values (first item of each tuple)
    values_product = math.prod(val for val, _ in less_common_three_pairs)
    return values_product


class Day01(unittest.TestCase):

    def __solution(self, data: str, a1: int, a2: int):
        input = _read_input(data)
        self.assertEqual(_answer1(input), a1, "answer 1")
        self.assertEqual(_answer2(input), a2, "answer 2")

    def test_sample(self):
        self.__solution("01-1", 186276, 193050)

    def test_day(self):
        self.__solution("01", 71020800, 31507434)
