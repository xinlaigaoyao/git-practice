"""
数据生成工具
用于生成随机测试数据和演示用的学生成绩
"""

import random

SAMPLE_NAMES = [
    "张三", "李四", "王五", "赵六", "钱七",
    "孙八", "周九", "吴十", "郑一", "陈二",
]


def generate_random_data(num_students=10):
    """生成随机学生成绩数据"""
    data = []
    names = random.sample(SAMPLE_NAMES, min(num_students, len(SAMPLE_NAMES)))
    for name in names:
        data.append({
            "name": name,
            "chinese": round(random.uniform(60, 100), 1),
            "math": round(random.uniform(60, 100), 1),
            "english": round(random.uniform(60, 100), 1),
        })
    return data


def load_demo_data(manager):
    """加载演示数据到 ScoreManager"""
    demo_data = generate_random_data(10)
    for item in demo_data:
        manager.add_student(item["name"], item["chinese"], item["math"], item["english"])
    print(f"[成功] 已加载 {len(demo_data)} 条演示数据")


if __name__ == "__main__":
    data = generate_random_data(5)
    for d in data:
        print(f"{d['name']}: 语文{d['chinese']} 数学{d['math']} 英语{d['english']}")
