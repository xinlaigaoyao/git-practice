"""
学生成绩管理系统
用于录入、查询和分析学生成绩数据
"""

from score_manager import ScoreManager
from data_generator import load_demo_data


def main():
    manager = ScoreManager()

    while True:
        print("\n" + "=" * 40)
        print("   学生成绩管理系统")
        print("=" * 40)
        print("1. 添加学生成绩")
        print("2. 查询学生成绩")
        print("3. 显示所有成绩")
        print("4. 显示统计信息")
        print("5. 导出成绩报告")
        print("6. 加载演示数据")
        print("0. 退出系统")
        print("=" * 40)

        choice = input("请选择操作 [0-6]: ").strip()

        if choice == "1":
            name = input("学生姓名: ").strip()
            try:
                chinese = float(input("语文成绩: "))
                math = float(input("数学成绩: "))
                english = float(input("英语成绩: "))
            except ValueError:
                print("[错误] 成绩请输入数字！")
                continue
            manager.add_student(name, chinese, math, english)
        elif choice == "2":
            name = input("输入要查询的学生姓名: ").strip()
            manager.query_student(name)
        elif choice == "3":
            manager.show_all()
        elif choice == "4":
            manager.show_statistics()
        elif choice == "5":
            manager.export_report()
        elif choice == "6":
            load_demo_data(manager)
        elif choice == "0":
            print("感谢使用，再见！")
            break
        else:
            print("[错误] 无效选项，请重新输入！")


if __name__ == "__main__":
    main()
