import common as c
import unittest


def _read_input(data: str) -> str | None:
    with c.open_file(data) as f:
        for line in f:
            return line
        return None


def _answer1(input) -> int:
    return 0


def _answer2(input) -> int:  # similarity score
    return 0


class Day02(unittest.TestCase):

    def __solution(self, data: str, a1: int, a2: int):
        input = _read_input(data)
        self.assertEqual(_answer1(input), a1, "answer 1")
        self.assertEqual(_answer2(input), a2, "answer 2")

    def test_sample(self):
        self.__solution("02-1", 16, 0)

    # A robot with program roygbv would travel a total distance of 11.
    # A robot with program vbgyor would travel a total distance of 30.
    # A robot with program vvvvvv would travel a total distance of 35.

    def test_day(self):
        self.__solution("02", 0, 0)
