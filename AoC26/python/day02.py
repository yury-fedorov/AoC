import common as c
import unittest


def _read_input(data: str) -> str | None:
    with c.open_file(data) as f:
        for line in f:
            return line
        return None


# The waypoints appear in a repeating pattern of six colors:
# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
_PATTERN = "roygbv"
_LENGTH = len(_PATTERN)


def _answer1(program: str) -> int:
    position = 0  # The robot starts at a red waypoint.
    distance = 0
    for waypoint in program:
        while True:
            i = _PATTERN.find(waypoint, position + 1)
            if i < 0:
                # till the end of the pattern there is no such a color
                distance += _LENGTH - position - 1
                # we reset the search
                position = -1
            else:
                # we found the color
                distance += i - position
                position = i
                break  # we found the color
    return distance


def _answer2(program) -> int:  # similarity score
    return 0


class Day02(unittest.TestCase):

    def __solution(self, data: str, a1: int, a2: int):
        program = _read_input(data)
        self.assertEqual(_answer1(program), a1, "answer 1")
        self.assertEqual(_answer2(program), a2, "answer 2")

    def test_sample1(self):
        self.__solution("02-1", 16, 0)

    def test_sample2(self):
        # A robot with program roygbv would travel a total distance of 11.
        self.__solution("02-2", 11, 0)

    def test_sample3(self):
        # A robot with program vbgyor would travel a total distance of 30.
        self.__solution("02-3", 30, 0)

    def test_sample4(self):
        # A robot with program vvvvvv would travel a total distance of 35.
        self.__solution("02-4", 35, 0)

    # def test_day(self):
    #     self.__solution("02", 0, 0)
