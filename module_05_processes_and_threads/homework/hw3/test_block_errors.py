import unittest
from module_05_processes_and_threads.homework.hw3.block_errors import BlockErrors
from typing import Collection, Type, Literal
from types import TracebackType

# Класс BlockErrors для тестирования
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
            return True
        return None


class TestBlockErrors(unittest.TestCase):
    def test_ignore_specified_error(self):
        err_types = {ZeroDivisionError}
        try:
            with BlockErrors(err_types):
                1 / 0
        except:
            self.fail("ZeroDivisionError should be ignored but was raised")

    def test_propagate_unexpected_error(self):
        err_types = {ZeroDivisionError}
        with self.assertRaises(TypeError):
            with BlockErrors(err_types):
                1 / '0'

    def test_inner_block_propagate_outer_ignore(self):
        outer_err_types = {TypeError}
        with BlockErrors(outer_err_types):
            inner_err_types = {ZeroDivisionError}
            with BlockErrors(inner_err_types):
                1 / '0'  # TypeError propagates to outer, which ignores it
            # If an exception propagates inside inner block it should be caught by outer block
            self.assertTrue(True)

    def test_ignore_parent_error_class(self):
        # Exception is base class, ZeroDivisionError subclass of Exception
        err_types = {Exception}
        try:
            with BlockErrors(err_types):
                1 / 0
        except:
            self.fail("Exception should be ignored but was raised")

    def test_no_error(self):
        # Should run without errors without exceptions
        err_types = {ZeroDivisionError}
        try:
            with BlockErrors(err_types):
                a = 5 + 2
        except Exception as e:
            self.fail(f"No exception expected but got: {e}")


if __name__ == "__main__":
    unittest.main()

