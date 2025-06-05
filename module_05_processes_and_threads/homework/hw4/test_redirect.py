import unittest
import io
import sys

from module_05_processes_and_threads.homework.hw4.redirect import Redirect


class TestRedirect(unittest.TestCase):
    def test_redirect_stdout(self):
        stdout_buffer = io.StringIO()
        with Redirect(stdout=stdout_buffer):
            print("Test stdout")
        self.assertEqual(stdout_buffer.getvalue(), "Test stdout\n")

    def test_redirect_stderr(self):
        stderr_buffer = io.StringIO()
        with self.assertRaises(Exception):  # Ожидаем исключение
            with Redirect(stderr=stderr_buffer):
                raise Exception("Test stderr")
        self.assertIn("Test stderr", stderr_buffer.getvalue())

    def test_redirect_both(self):
        stdout_buffer = io.StringIO()
        stderr_buffer = io.StringIO()
        with self.assertRaises(Exception):  # Ожидаем исключение
            with Redirect(stdout=stdout_buffer, stderr=stderr_buffer):
                print("Test stdout")
                raise Exception("Test stderr")
        self.assertEqual(stdout_buffer.getvalue(), "Test stdout\n")
        self.assertIn("Test stderr", stderr_buffer.getvalue())


if __name__ == '__main__':
    with open('test_results.txt', 'a') as test_file_stream:
        runner = unittest.TextTestRunner(stream=test_file_stream)
        unittest.main(testRunner=runner)