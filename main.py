import random
import time
import os


class Student:
    def __init__(self, sid, name, gender, cls, college):
        self.sid = sid
        self.name = name
        self.gender = gender
        self.cls = cls
        self.college = college

    def __str__(self):
        return f"学号:{self.sid} 姓名:{self.name} 性别:{self.gender} 班级:{self.cls} 学院:{self.college}"


class ExamSystem:
    def __init__(self):
        self.students = []

    @staticmethod
    def is_number(s):
        return s.isdigit()

    def load_students(self):
        try:
            with open("人工智能编程语言学生名单.txt", "r", encoding="utf-8") as f:
                next(f)
                for line in f:
                    parts = line.strip().split()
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

# 查询学生
sid = input("请输入学号：")
stu = system.find_student(sid)

if stu:
    print(stu)
else:
    print("未找到该学号学生")


# ===== 随机点名 =====
while True:
    num_str = input("请输入点名人数：")

    if not ExamSystem.is_number(num_str):
        print("输入必须为数字")
        continue

    num = int(num_str)

    if num > len(system.students):
        print("人数超过学生总数！")
        continue

    break

selected = random.sample(system.students, num)

print("\n随机点名结果：")
for stu in selected:
    print(stu)


# ===== 考场安排 =====
exam_list = system.students[:]
random.shuffle(exam_list)

now = time.strftime("%Y-%m-%d %H:%M:%S")

with open("考场安排表.txt", "w", encoding="utf-8") as f:
    f.write(f"生成时间：{now}\n")
    for i, stu in enumerate(exam_list, start=1):
        f.write(f"{i} {stu.name} {stu.sid}\n")

print("\n考场安排表已生成：考场安排表.txt")


# ===== 生成准考证 =====
os.makedirs("准考证", exist_ok=True)

for i, stu in enumerate(exam_list, start=1):
    filename = os.path.join("准考证", f"{i:02d}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("人工智能编程语言考试准考证\n")
        f.write("=========================\n")
        f.write(f"座位号：{i}\n")
        f.write(f"姓名：{stu.name}\n")
        f.write(f"学号：{stu.sid}\n")
        f.write(f"学院：{stu.college}\n")

print("准考证已生成在 '准考证' 文件夹中")