from typing import Collection, Type, Literal
from types import TracebackType
import unittest

class BlockErrors:
    def __init__(self, errors: Collection[Type[BaseException]]) -> None:
        self.errors = errors

    def __enter__(self) -> None:
        pass

    def __exit__(
            self,
            exc_type: Type[BaseException] | None,
            exc_val: BaseException | None,
            exc_tb: TracebackType | None
    ) -> Literal[True] | None:
        if exc_type is not None and issubclass(exc_type, tuple(self.errors)):
            return True  # Игнорируем исключение
        return None  # Прокидываем исключение выше

class TestBlockErrors(unittest.TestCase):
    def test_ignore_zero_division_error(self):
        err_types = {ZeroDivisionError}
        try:
            with BlockErrors(err_types):
                a = 1 / 0
        except:
            self.fail("ZeroDivisionError was not ignored")

    def test_propagate_type_error(self):
        err_types = {ZeroDivisionError}
        with self.assertRaises(TypeError):
            with BlockErrors(err_types):
                a = 1 / '0'

    def test_inner_block_ignore(self):
        outer_err_types = {TypeError}
        with BlockErrors(outer_err_types):
            inner_err_types = {ZeroDivisionError}
            with BlockErrors(inner_err_types):
                a = 1 / '0'  # TypeError propagated to outer
            # Внутренний блок не должен поднять исключение
            self.assertTrue(True)
        # Внешний блок тоже не должен поднять исключение

    def test_ignore_exception(self):
        err_types = {Exception}
        try:
            with BlockErrors(err_types):
                a = 1 / '0'
        except:
            self.fail("Exception was not ignored")

if __name__ == '__main__':
    unittest.main()


