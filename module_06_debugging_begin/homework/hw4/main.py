LOG_FILE = 'skillbox_json_messages.log'
import typing
import json
import collections
def read_logs():
    with open(LOG_FILE, 'r') as file:
        logs = [json.loads(line) for line in file]
    return logs

def task1() -> typing.Dict[str, int]:
    """
    1. Сколько было сообщений каждого уровня за сутки.
    @return: словарь вида {уровень: количество}
    """
    logs = read_logs()
    level_count = collections.Counter(log['level'] for log in logs)
    return dict(level_count)

def task2() -> int:
    """
    2. В какой час было больше всего логов.
    @return: час
    """
    logs = read_logs()
    hour_count = collections.Counter(log['time'][:2] for log in logs)
    most_common_hour = hour_count.most_common(1)[0][0]
    return int(most_common_hour)

def task3() -> int:
    """
    3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
    @return: количество логов
    """
    logs = read_logs()
    critical_count = sum(1 for log in logs if log['level'] == 'CRITICAL' and '05:00:00' <= log['time'] <= '05:20:00')
    return critical_count

def task4() -> int:
    """
    4. Сколько сообщений содержат слово dog.
    @return: количество сообщений
    """
    logs = read_logs()
    # dog_count = sum(1 for log in logs if 'dog' in log['message'])
    dog_count = sum(1 for log in logs if any(word.lower() == 'dog' for word in log['message'].split()))
    return dog_count

def task5() -> str:
    """
    5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
    @return: слово
    """
    logs = read_logs()
    warning_messages = [log['message'] for log in logs if log['level'] == 'WARNING']
    words = typing.Counter(word for message in warning_messages for word in message.split())
    most_common_word = words.most_common(1)
    return most_common_word[0][0] if most_common_word else ''

if __name__ == '__main__':
    tasks = (task1, task2, task3, task4, task5)
    for i, task_fun in enumerate(tasks, 1):
        task_answer = task_fun()
        print(f'{i}. {task_answer}')

