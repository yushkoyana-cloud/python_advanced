import logging
import random
import time
from typing import List

logger = logging.getLogger(__name__)

def get_data_line(sz: int) -> List[int]:
    try:
        logger.debug("Enter get_data_line")
        return [random.randint(-(2 ** 31), 2 ** 31 - 1) for _ in range(sz)]
    finally:
        logger.debug("Leave get_data_line")

def measure_me(nums: List[int]) -> List[List[int]]:
    logger.debug("Enter measure_me")
    start_time = time.time()  # Запоминаем время начала выполнения
    results = []
    nums.sort()

    for i in range(len(nums) - 2):
        logger.debug(f"Iteration {i}")
        left = i + 1
        right = len(nums) - 1
        target = 0 - nums[i]
        if i == 0 or nums[i] != nums[i - 1]:
            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    logger.debug(f"Found {target}")
                    results.append([nums[i], nums[left], nums[right]])
                    logger.debug(
                        f"Appended {[nums[i], nums[left], nums[right]]} to result"
                    )
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif s < target:
                    logger.debug(f"Increment left (left, right) = {left, right}")
                    left += 1
                else:
                    logger.debug(f"Decrement right (left, right) = {left, right}")
                    right -= 1

    end_time = time.time()  # Запоминаем время окончания выполнения
    elapsed_time = end_time - start_time  # Вычисляем время выполнения
    logger.info(f"Execution time for measure_me: {elapsed_time:.6f} seconds")  # Логируем время выполнения
    logger.debug("Leave measure_me")

    return results

if __name__ == "__main__":
    logging.basicConfig(level="INFO")
    total_time = 0
    for it in range(15):
        data_line = get_data_line(10 ** 3)
        measure_me(data_line)
