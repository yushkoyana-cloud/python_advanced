from types import TracebackType
from typing import Type, Literal, IO
import sys
import traceback

class Redirect:
    def __init__(self, *, stdout: IO = None, stderr: IO = None) -> None:
        self._new_stdout = stdout
        self._new_stderr = stderr
        self._old_stdout = None
        self._old_stderr = None

    def __enter__(self):
        self._old_stdout = sys.stdout
        self._old_stderr = sys.stderr

        if self._new_stdout is not None:
            sys.stdout = self._new_stdout
        if self._new_stderr is not None:
            sys.stderr = self._new_stderr

        return self

    def __exit__(
            self,
            exc_type: Type[BaseException] | None,
            exc_value: BaseException | None,
            exc_traceback: TracebackType | None
    ) -> Literal[True] | None:
        sys.stdout = self._old_stdout
        sys.stderr = self._old_stderr

        if exc_type is not None and self._new_stderr is not None:
            traceback.print_exception(exc_type, exc_value, exc_traceback, file=self._new_stderr)

        return None  # Не подавляем исключение

# Пример использования
if __name__ == '__main__':
    print('Hello stdout')
    with open('stdout.txt', 'w') as stdout_file, open('stderr.txt', 'w') as stderr_file:
        with Redirect(stdout=stdout_file, stderr=stderr_file):
            print('Hello stdout.txt')
            raise Exception('Hello stderr.txt')  # Это исключение будет записано в stderr.txt

    try:
        print('Hello stdout again')
        raise Exception('Hello stderr')  # Это исключение будет обработано
    except Exception as e:
        print(e, file=sys.stderr)  # Вывод сообщения исключения в stderr
