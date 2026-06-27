"""
实验三 任务3.1：在feature分支中添加平均值计算函数
作者：董俊豪
学号：2550204201
"""


def calculate_average(numbers: list) -> float:
    """
    计算列表中所有数字的平均值。

    参数:
        numbers: 包含数字的列表

    返回:
        平均值（浮点数）
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


if __name__ == '__main__':
    test_list = [1, 2, 3, 4, 5]
    result = calculate_average(test_list)
    print(f"列表 {test_list} 的平均值是：{result}")
