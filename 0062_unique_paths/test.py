"""
LeetCode 0062. 不同路径 测试用例
"""

import unittest
from solution import Solution


class TestUniquePaths(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example1(self):
        """测试示例 1"""
        m, n = 3, 7
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 28)

    def test_example2(self):
        """测试示例 2"""
        m, n = 3, 2
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 3)

    def test_example3(self):
        """测试示例 3"""
        m, n = 7, 3
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 28)

    def test_example4(self):
        """测试示例 4"""
        m, n = 3, 3
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 6)

    def test_edge_case_single_cell(self):
        """测试边界情况 - 1x1 网格"""
        m, n = 1, 1
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 1)

    def test_edge_case_single_row(self):
        """测试边界情况 - 单行网格"""
        m, n = 1, 5
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 1)

    def test_edge_case_single_column(self):
        """测试边界情况 - 单列网格"""
        m, n = 5, 1
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 1)

    def test_edge_case_two_by_two(self):
        """测试边界情况 - 2x2 网格"""
        m, n = 2, 2
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 2)

    def test_edge_case_two_by_three(self):
        """测试边界情况 - 2x3 网格"""
        m, n = 2, 3
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 3)

    def test_edge_case_four_by_four(self):
        """测试边界情况 - 4x4 网格"""
        m, n = 4, 4
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 20)

    def test_edge_case_ten_by_ten(self):
        """测试边界情况 - 10x10 网格"""
        m, n = 10, 10
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 48620)

    def test_edge_case_max_single_row(self):
        """测试边界情况 - 最大单行 n=100"""
        m, n = 1, 100
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 1)

    def test_edge_case_large_answer(self):
        """测试边界情况 - 较大答案且不超过 2 * 10^9"""
        m, n = 51, 9
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, 1916797311)


if __name__ == '__main__':
    # 支持命令行参数选择运行特定测试用例
    # 例如: python test.py TestUniquePaths.test_example1
    # 或者: python test.py -k test_example1
    unittest.main(verbosity=2)
