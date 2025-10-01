import subprocess


def process_count(username: str) -> int:
    try:
        # Команда tasklist для получения процессов по имени пользователя
        result = subprocess.run(
            ['tasklist', '/FI', f'USERNAME eq {username}', '/FO', 'CSV', '/NH'],
            capture_output=True,
            text=True,
            check=True
        )
        # Подсчет строк (каждая строка - один процесс)
        lines = result.stdout.strip().splitlines()
        # Убираем пустые строки
        count = len([line for line in lines if line.strip()])
        print(f"Количество процессов пользователя {username}: {count}")
        return count
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при подсчете процессов пользователя {username}: {e}")
        return 0


def total_memory_usage(root_pid: int) -> float:
    try:
        # Сначала получим общий объем физической памяти в байтах
        result = subprocess.run(
            ['wmic', 'computersystem', 'get', 'TotalPhysicalMemory', '/VALUE'],
            capture_output=True,
            text=True,
            check=True
        )
        total_memory_line = [line for line in result.stdout.splitlines() if 'TotalPhysicalMemory' in line][0]
        total_memory_bytes = int(total_memory_line.split('=')[1])

        # Функция для рекурсивного сбора всех дочерних PID
        def get_all_child_pids(pid):
            try:
                result = subprocess.run(
                    ['wmic', 'process', 'where', f'ParentProcessId={pid}', 'get', 'ProcessId', '/VALUE'],
                    capture_output=True,
                    text=True,
                    check=True
                )
                pids = []
                for line in result.stdout.splitlines():
                    if 'ProcessId' in line:
                        child_pid = int(line.split('=')[1])
                        pids.append(child_pid)
                        # Рекурсивно получаем PID детей этого ребенка
                        pids.extend(get_all_child_pids(child_pid))
                return pids
            except subprocess.CalledProcessError:
                return []

        # Собираем все PID дерева процессов
        all_pids = [root_pid] + get_all_child_pids(root_pid)

        # Суммируем память всех процессов в дереве
        total_used_memory_bytes = 0
        for pid in all_pids:
            try:
                result = subprocess.run(
                    ['wmic', 'process', 'where', f'ProcessId={pid}', 'get', 'WorkingSetSize', '/VALUE'],
                    capture_output=True,
                    text=True,
                    check=True
                )
                for line in result.stdout.splitlines():
                    if 'WorkingSetSize' in line:
                        memory_bytes = int(line.split('=')[1])
                        total_used_memory_bytes += memory_bytes
            except subprocess.CalledProcessError:
                # Если процесс уже завершился, пропускаем
                continue

        # Переводим в проценты
        memory_usage_percent = (total_used_memory_bytes / total_memory_bytes) * 100.0
        print(f"Суммарное использование памяти деревом процессов с корнем {root_pid}: {memory_usage_percent:.2f}%")
        return memory_usage_percent

    except subprocess.CalledProcessError as e:
        print(f"Ошибка при анализе использования памяти для PID {root_pid}: {e}")
        return 0.0


# Пример использования
if __name__ == "__main__":
    # Пример подсчета процессов текущего пользователя
    import getpass

    current_user = getpass.getuser()
    process_count(current_user)

    # Пример анализа использования памяти для процесса с PID 1 (обычно это системный процесс)
    total_memory_usage(1)