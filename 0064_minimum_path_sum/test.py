"""
LeetCode 0064. 最小路径和 测试用例
"""

import unittest
from solution import Solution


class TestMinPathSum(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example1(self):
        """测试示例 1"""
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 7)

    def test_example2(self):
        """测试示例 2"""
        grid = [[1, 2, 3], [4, 5, 6]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 12)

    def test_edge_case_single_cell(self):
        """测试边界情况 - 单个格子"""
        grid = [[5]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 5)

    def test_edge_case_single_zero(self):
        """测试边界情况 - 单个 0"""
        grid = [[0]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 0)

    def test_edge_case_single_row(self):
        """测试边界情况 - 单行网格"""
        grid = [[1, 2, 3]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 6)

    def test_edge_case_single_column(self):
        """测试边界情况 - 单列网格"""
        grid = [[1], [2], [3]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 6)

    def test_edge_case_two_by_two(self):
        """测试边界情况 - 2x2 网格"""
        grid = [[1, 2], [1, 1]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 3)

    def test_edge_case_all_zeros(self):
        """测试边界情况 - 全为 0"""
        grid = [[0, 0], [0, 0]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 0)

    def test_edge_case_greedy_fails(self):
        """测试边界情况 - 局部贪心不是最优"""
        grid = [[1, 2, 5], [3, 2, 1]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 6)

    def test_edge_case_larger_grid(self):
        """测试边界情况 - 稍大网格"""
        grid = [[1, 3, 1, 2], [1, 5, 1, 3], [4, 2, 1, 1]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 8)

    def test_edge_case_prefer_down_then_right(self):
        """测试边界情况 - 先向下再向右更优"""
        grid = [[1, 2], [5, 6], [1, 1]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 8)

    def test_edge_case_single_row_with_larger_values(self):
        """测试边界情况 - 单行较大数值"""
        grid = [[9, 1, 4, 8]]
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, 22)


if __name__ == '__main__':
    # 支持命令行参数选择运行特定测试用例
    # 例如: python test.py TestMinPathSum.test_example1
    # 或者: python test.py -k test_example1
    unittest.main(verbosity=2)
