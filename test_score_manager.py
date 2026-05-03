"""
成绩管理模块测试脚本
"""

from score_manager import ScoreManager
from data_generator import generate_random_data


def test_add_and_query():
    """测试添加和查询功能"""
    manager = ScoreManager()
    manager.add_student("测试学生", 85, 90, 78)
    assert "测试学生" in manager.students, "添加学生失败"
    assert manager.students["测试学生"]["语文"] == 85, "语文成绩错误"
    assert manager.students["测试学生"]["数学"] == 90, "数学成绩错误"
    assert manager.students["测试学生"]["英语"] == 78, "英语成绩错误"


def test_statistics():
    """测试统计功能"""
    manager = ScoreManager()
    for item in generate_random_data(5):
        manager.add_student(
            item["name"], item["chinese"], item["math"], item["english"]
        )
    assert len(manager.students) == 5, "学生数量错误"


def test_empty_manager():
    """测试空数据状态"""
    manager = ScoreManager()
    assert len(manager.students) == 0, "初始状态应为空"


if __name__ == "__main__":
    test_add_and_query()
    print("[PASS] 添加查询测试通过")
    test_statistics()
    print("[PASS] 统计功能测试通过")
    test_empty_manager()
    print("[PASS] 空状态测试通过")
    print("\n所有测试通过!")
