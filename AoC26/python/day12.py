import common as c
import unittest


def _read_input(data: str):
    result = []
    with c.open_file(data) as f:
        for line in f:
            result.append(int(line))
    return result


def _answer1(input) -> int:
    return 0


def _answer2(input) -> int:  # similarity score
    return 0


class Day12(unittest.TestCase):

    def __solution(self, data: str, a1: int, a2: int):
        input = _read_input(data)
        self.assertEqual(_answer1(input), a1, "answer 1")
        self.assertEqual(_answer2(input), a2, "answer 2")

    def test_sample(self):
        self.__solution("01-1", 0, 0)

    def test_day(self):
        self.__solution("01", 0, 0)
