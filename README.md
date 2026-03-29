焦正瑞25361028第二次人工智能编程作业
1. 任务拆解与 AI 协作策略

在正式编写代码前，我将“学生信息与考场管理系统”拆分为多个小任务，并逐步与 AI 协作完成。

步骤1：
先让 AI 设计 Student 数据类，仅包含学生基本信息（姓名、性别、班级、学号、学院），并实现 `__init__` 和 `__str__` 方法，用于对象初始化和信息打印。

步骤2：
再让 AI 设计 ExamSystem 主控制类，实现：

* 读取『人工智能编程语言学生名单.txt』
* 存储学生对象列表
* 学号查找功能

步骤3：
让 AI 增加随机点名功能，并要求：

* 使用 random 模块
* 处理用户输入异常
* 限制点名人数

步骤4：
继续扩展功能，要求 AI 实现：

* 生成考场安排表.txt
* 添加生成时间
* 打乱学生顺序

步骤5：
最后让 AI 实现：

* 创建“准考证”文件夹
* 按座位生成 01.txt、02.txt 等文件

步骤6：
我对 AI 代码逐行阅读，并补充中文注释，完成最终代码审查。
2. 核心 Prompt 迭代记录

初代 Prompt：
“帮我写一个学生信息管理系统，能读取文件并查找学生信息。”

AI 生成的问题/缺陷：

1. 没有使用面向对象编程
2. 没有 Student 类
3. 没有异常处理
4. 使用了未讲授的 pandas 库
5. 没有生成准考证功能

优化后的 Prompt (追问)：
“请使用 Python 标准库实现，必须使用面向对象编程，定义 Student 类和 ExamSystem 类，必须包含异常处理，不允许使用 pandas 等第三方库，并实现随机点名、生成考场安排表和准考证文件功能。”

优化结果：
AI 生成代码符合以下要求：

* 使用 Student 类
* 使用 ExamSystem 类
* 使用 try-except
* 使用 random、os、time 标准库
* 功能完整

最终代码满足工程规范要求。

3. Debug 与异常处理记录
报错类型/漏洞现象：
程序运行时报错：

FileNotFoundError: [Errno 2] No such file or directory: '人工智能编程语言学生名单.txt'

解决过程：

我查看 Traceback，发现程序找不到学生名单文件。
原因是该 txt 文件没有放在 PyCharm 项目根目录。

解决步骤：

1. 将『人工智能编程语言学生名单.txt』复制到项目目录
2. 或修改代码为绝对路径
3. 最终选择使用相对路径并添加异常处理

修改代码：
try:
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
except FileNotFoundError:
    print("学生名单文件未找到！")
程序恢复正常运行。

4. 人工代码审查 (Code Review)
python
class Student:
    def __init__(self, name, gender, clazz, sid, college):
        self.name = name      # 保存学生姓名
        self.gender = gender  # 保存学生性别
        self.clazz = clazz    # 保存班级
        self.sid = sid        # 保存学号
        self.college = college # 保存学院

    def __str__(self):
        # 当print学生对象时，返回格式化字符串
        return f"学号:{self.sid} 姓名:{self.name} 性别:{self.gender} 班级:{self.clazz} 学院:{self.college}"


class ExamSystem:
    def __init__(self, filename):
        self.students = []   # 创建空列表存储学生对象
        self.load_students(filename)  # 调用加载学生函数

    def load_students(self, filename):
        try:
            # 以只读方式打开文件
            with open(filename, "r", encoding="utf-8") as f:
                lines = f.readlines()  # 读取所有行

            # 跳过表头，从第二行开始读取
            for line in lines[1:]:
                parts = line.strip().split()  # 按空格拆分
                name = parts[1]
                gender = parts[2]
                clazz = parts[3]
                sid = parts[4]
                college = parts[5]

                # 创建Student对象
                stu = Student(name, gender, clazz, sid, college)

                # 加入学生列表
                self.students.append(stu)

        except FileNotFoundError:
            print("学生名单文件未找到")

以上代码实现功能：
1. 定义 Student 类保存学生信息
2. 定义 ExamSystem 类作为系统核心
3. 从 txt 文件读取学生数据
4. 创建学生对象并存入列表
5. 使用 try-except 处理文件异常
