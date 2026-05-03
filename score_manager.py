"""
成绩管理核心模块
提供学生成绩的增删改查与统计分析功能
"""


class ScoreManager:
    def __init__(self):
        self.students = {}  # {姓名: {科目: 分数}}

    def add_student(self, name, chinese, math, english):
        """添加或更新学生成绩"""
        self.students[name] = {
            "语文": chinese,
            "数学": math,
            "英语": english,
        }
        print(f"[成功] 已为 {name} 添加/更新成绩")

    def query_student(self, name):
        """查询指定学生的成绩"""
        if name in self.students:
            scores = self.students[name]
            total = sum(scores.values())
            avg = total / len(scores)
            print(f"\n--- {name} 的成绩 ---")
            for subject, score in scores.items():
                print(f"  {subject}: {score}")
            print(f"  总分: {total}")
            print(f"  平均分: {avg:.2f}")
        else:
            print(f"[提示] 未找到 {name} 的成绩记录")

    def show_all(self):
        """显示所有学生成绩"""
        if not self.students:
            print("[提示] 暂无学生成绩数据")
            return
        print("\n--- 所有学生成绩 ---")
        for name, scores in self.students.items():
            total = sum(scores.values())
            avg = total / len(scores)
            print(f"{name:　<6} 语文:{scores['语文']:6.1f} 数学:{scores['数学']:6.1f} "
                  f"英语:{scores['英语']:6.1f} 总分:{total:6.1f} 均分:{avg:5.2f}")

    def show_statistics(self):
        """显示各科统计信息"""
        if not self.students:
            print("[提示] 暂无学生成绩数据")
            return
        subjects = ["语文", "数学", "英语"]
        print("\n--- 成绩统计 ---")
        for subject in subjects:
            scores = [s[subject] for s in self.students.values()]
            print(f"{subject}: "
                  f"最高={max(scores):.0f}, "
                  f"最低={min(scores):.0f}, "
                  f"平均={sum(scores)/len(scores):.1f}")

    def export_report(self):
        """导出成绩报告到文件"""
        if not self.students:
            print("[提示] 暂无学生成绩数据，无法导出")
            return
        filename = "成绩报告.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write("学生成绩报告\n")
            f.write("=" * 40 + "\n\n")
            for name, scores in self.students.items():
                total = sum(scores.values())
                avg = total / len(scores)
                f.write(f"姓名: {name}\n")
                for subject, score in scores.items():
                    f.write(f"  {subject}: {score}\n")
                f.write(f"  总分: {total}  平均分: {avg:.2f}\n\n")
        print(f"[成功] 报告已导出到 {filename}")
