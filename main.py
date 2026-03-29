class Student:
    def __init__(self, sid, name, gender, cls, college):
        self.sid = sid        # 学号
        self.name = name      # 姓名
        self.gender = gender  # 性别
        self.cls = cls        # 班级
        self.college = college  # 学院

    def __str__(self):
        return f"学号:{self.sid} 姓名:{self.name} 性别:{self.gender} 班级:{self.cls} 学院:{self.college}"


class ExamSystem:
    def __init__(self):
        self.students = []  # 用于存放 Student 对象的列表

    @staticmethod
    def is_number(s):
        return s.isdigit()

    def load_students(self):
        try:
            with open("人工智能编程语言学生名单.txt", "r", encoding="utf-8") as f:
                next(f)  # 跳过表头
                for line in f:
                    parts = line.strip().split()
                    # 按顺序：序号, 姓名, 性别, 班级, 学号, 学院
                    if len(parts) == 6:
                        _, name, gender, cls, sid, college = parts
                        stu = Student(sid, name, gender, cls, college)
                        self.students.append(stu)
        except FileNotFoundError:
            print("错误：学生名单文件未找到！")

    def find_student(self, sid):
        for stu in self.students:
            if stu.sid == sid:
                return stu
        return None


# ===== 主程序 =====
system = ExamSystem()
system.load_students()

sid = input("请输入学号：")
stu = system.find_student(sid)

if stu:
    print(stu)
else:
    print("未找到该学号学生")