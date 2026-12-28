#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
调试脚本 - 可以单独运行和调试单个测试用例
使用方法：
1. 直接在 IDE 中运行此文件（可以打断点）
2. 或者命令行运行：python debug.py
3. 修改下面的测试函数调用来选择要调试的测试用例
"""

from solution import Solution


def test_example1():
    """测试示例 1"""
    solution = Solution()
    grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
    expected = 7

    # 在这里打断点调试
    result = solution.minPathSum(grid)

    print(f"输入: grid = {grid}")
    print(f"输出: result = {result}")
    print(f"期望: {expected}")
    print(f"结果: {'✅ 通过' if result == expected else '❌ 失败'}")


def test_example2():
    """测试示例 2"""
    solution = Solution()
    grid = [[1, 2, 3], [4, 5, 6]]
    expected = 12

    result = solution.minPathSum(grid)

    print(f"输入: grid = {grid}")
    print(f"输出: result = {result}")
    print(f"期望: {expected}")
    print(f"结果: {'✅ 通过' if result == expected else '❌ 失败'}")


def test_edge_case_single_cell():
    """测试边界情况 - 单个格子"""
    solution = Solution()
    grid = [[5]]
    expected = 5

    result = solution.minPathSum(grid)

    print(f"输入: grid = {grid}")
    print(f"输出: result = {result}")
    print(f"期望: {expected}")
    print(f"结果: {'✅ 通过' if result == expected else '❌ 失败'}")


def test_edge_case_single_row():
    """测试边界情况 - 单行网格"""
    solution = Solution()
    grid = [[1, 2, 3]]
    expected = 6

    result = solution.minPathSum(grid)

    print(f"输入: grid = {grid}")
    print(f"输出: result = {result}")
    print(f"期望: {expected}")
    print(f"结果: {'✅ 通过' if result == expected else '❌ 失败'}")


def test_edge_case_greedy_fails():
    """测试边界情况 - 局部贪心不是最优"""
    solution = Solution()
    grid = [[1, 2, 5], [3, 2, 1]]
    expected = 6

    result = solution.minPathSum(grid)

    print(f"输入: grid = {grid}")
    print(f"输出: result = {result}")
    print(f"期望: {expected}")
    print(f"结果: {'✅ 通过' if result == expected else '❌ 失败'}")


def test_custom():
    """自定义测试 - 在这里添加你自己的测试用例"""
    solution = Solution()
    grid = [[1, 3, 1, 2], [1, 5, 1, 3], [4, 2, 1, 1]]
    expected = 8

    result = solution.minPathSum(grid)

    print(f"输入: grid = {grid}")
    print(f"输出: result = {result}")
    print(f"期望: {expected}")
    print(f"结果: {'✅ 通过' if result == expected else '❌ 失败'}")


# 选择要运行的测试用例（修改这里来选择不同的测试）
if __name__ == '__main__':
    # 取消注释你想要运行的测试用例

    test_example1()      # 运行示例 1
    # test_example2()    # 运行示例 2
    # test_edge_case_single_cell()   # 运行边界情况 - 单个格子
    # test_edge_case_single_row()    # 运行边界情况 - 单行网格
    # test_edge_case_greedy_fails()  # 运行边界情况 - 局部贪心不是最优
    # test_custom()      # 运行自定义测试
