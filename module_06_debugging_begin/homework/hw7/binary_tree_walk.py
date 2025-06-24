import itertools
import logging
import random
from collections import deque
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger("tree_walk")


@dataclass
class BinaryTreeNode:
    val: int
    left: Optional["BinaryTreeNode"] = None
    right: Optional["BinaryTreeNode"] = None

    def __repr__(self):
        return f"<BinaryTreeNode[{self.val}]>"


def walk(root: BinaryTreeNode):
    queue = deque([root])

    while queue:
        node = queue.popleft()

        logger.info(f"Visiting {node!r}")

        if node.left:
            logger.debug(
                f"{node!r} left is not empty. Adding {node.left!r} to the queue"
            )
            queue.append(node.left)

        if node.right:
            logger.debug(
                f"{node!r} right is not empty. Adding {node.right!r} to the queue"
            )
            queue.append(node.right)


counter = itertools.count(random.randint(1, 10 ** 6))


def get_tree(max_depth: int, level: int = 1) -> Optional[BinaryTreeNode]:
    if max_depth == 0:
        return None

    node_left = get_tree(max_depth - 1, level=level + 1)
    node_right = get_tree(max_depth - 1, level=level + 1)
    node = BinaryTreeNode(val=next(counter), left=node_left, right=node_right)

    return node


def restore_tree(path_to_log_file: str) -> BinaryTreeNode:
    # Словарь для хранения узлов по их значениям
    nodes = {}

    # Чтение логов из файла
    with open(path_to_log_file, 'r') as file:
        for line in file:
            # Извлечение номера узла из строки лога
            parts = line.strip().split()
            if len(parts) > 1:
                node_value = int(parts[1])
                # Создание узла и добавление его в словарь
                if node_value not in nodes:
                    nodes[node_value] = BinaryTreeNode(node_value)

                # Если есть потомки, добавляем их
                if len(parts) > 2:
                    left_value = int(parts[2])
                    if left_value not in nodes:
                        nodes[left_value] = BinaryTreeNode(left_value)
                    nodes[node_value].left = nodes[left_value]

                if len(parts) > 3:
                    right_value = int(parts[3])
                    if right_value not in nodes:
                        nodes[right_value] = BinaryTreeNode(right_value)
                    nodes[node_value].right = nodes[right_value]

    # Предполагаем, что корень дерева - это первый узел в логах
    root_value = int(line.strip().split()[1])
    return nodes[root_value]


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(levelname)s:%(message)s",
        filename="walk_log_4.txt",
    )

    root = get_tree(7)
    walk(root)
