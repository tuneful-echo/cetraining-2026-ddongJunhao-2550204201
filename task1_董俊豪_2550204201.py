"""
实验一 任务1.2：统计文本文件中每个单词出现的次数
作者：董俊豪
学号：2550204201
"""

import re
from collections import Counter


def count_words(file_path: str) -> dict[str, int]:
    """
    统计指定文本文件中每个单词出现的次数。

    参数:
        file_path: 文本文件的路径

    返回:
        字典，键为单词（小写），值为出现次数
    """
    # 读取文件内容
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # 使用正则表达式提取单词（只保留字母）
    words = re.findall(r'[a-zA-Z]+', text.lower())

    # 使用 Counter 统计单词出现次数
    word_counts = Counter(words)

    return dict(word_counts)


if __name__ == '__main__':
    import sys

    if len(sys.argv) != 2:
        print("用法: python task1_董俊豪_2550204201.py <文件路径>")
        sys.exit(1)

    file_path = sys.argv[1]
    result = count_words(file_path)

    # 按出现次数从多到少排序输出
    print("单词统计结果（按次数降序）：")
    print("-" * 30)
    for word, count in sorted(result.items(), key=lambda x: x[1], reverse=True):
        print(f"{word}: {count}")
