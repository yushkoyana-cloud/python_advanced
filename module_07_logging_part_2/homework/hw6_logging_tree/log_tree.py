import logging
import logging_tree

# Настройка логирования (пример)
logging.basicConfig(level=logging.DEBUG)
logger1 = logging.getLogger('logger1')
logger2 = logging.getLogger('logger1.sublogger1')
logger3 = logging.getLogger('logger1.sublogger2')
logger4 = logging.getLogger('logger2')

# Получение структуры логгеров
tree_description = logging_tree.format.build_description()

# Запись структуры в файл
with open('logging_tree.txt', 'w', encoding='utf-8') as f:
    f.write(tree_description)
