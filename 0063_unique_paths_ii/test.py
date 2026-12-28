"""
LeetCode 0063. 不同路径 II 测试用例
"""

import unittest
from solution import Solution


class TestUniquePathsWithObstacles(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example1(self):
        """测试示例 1"""
        obstacle_grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 2)

    def test_example2(self):
        """测试示例 2"""
        obstacle_grid = [[0, 1], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 1)

    def test_edge_case_single_empty_cell(self):
        """测试边界情况 - 单个空位"""
        obstacle_grid = [[0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 1)

    def test_edge_case_single_obstacle_cell(self):
        """测试边界情况 - 起点即障碍物"""
        obstacle_grid = [[1]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 0)

    def test_edge_case_end_blocked(self):
        """测试边界情况 - 终点有障碍物"""
        obstacle_grid = [[0, 0], [0, 1]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 0)

    def test_edge_case_start_blocked(self):
        """测试边界情况 - 起点有障碍物"""
        obstacle_grid = [[1, 0], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 0)

    def test_edge_case_no_obstacle(self):
        """测试边界情况 - 无障碍物的 3x3 网格"""
        obstacle_grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 6)

    def test_edge_case_fully_blocked(self):
        """测试边界情况 - 中间整行被堵住"""
        obstacle_grid = [[0, 0], [1, 1], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 0)

    def test_edge_case_first_row_obstacle(self):
        """测试边界情况 - 首行出现障碍物后右侧不可达"""
        obstacle_grid = [[0, 1, 0], [0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 1)

    def test_edge_case_first_column_obstacle(self):
        """测试边界情况 - 首列出现障碍物后下方不可达"""
        obstacle_grid = [[0, 0], [1, 0], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 1)

    def test_edge_case_single_row_blocked(self):
        """测试边界情况 - 单行且中间有障碍物"""
        obstacle_grid = [[0, 1, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 0)

    def test_edge_case_single_row_open(self):
        """测试边界情况 - 单行且无障碍物"""
        obstacle_grid = [[0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 1)

    def test_edge_case_single_column_open(self):
        """测试边界情况 - 单列且无障碍物"""
        obstacle_grid = [[0], [0], [0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 1)

    def test_edge_case_single_column_blocked(self):
        """测试边界情况 - 单列且中间有障碍物"""
        obstacle_grid = [[0], [1], [0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 0)

    def test_edge_case_only_one_path_left(self):
        """测试边界情况 - 障碍物迫使只剩一条路径"""
        obstacle_grid = [[0, 0, 0], [1, 1, 0], [0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 1)

    def test_edge_case_obstacle_near_end(self):
        """测试边界情况 - 终点附近有障碍物"""
        obstacle_grid = [[0, 0, 1], [0, 0, 0], [0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        self.assertEqual(result, 5)


if __name__ == '__main__':
    # 支持命令行参数选择运行特定测试用例
    # 例如: python test.py TestUniquePathsWithObstacles.test_example1
    # 或者: python test.py -k test_example1
    unittest.main(verbosity=2)
