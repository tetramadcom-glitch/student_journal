import sqlite3

conn = sqlite3.connect('student_journal.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    major TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT,
    instructor TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS student_courses (
    student_id INTEGER,
    course_id INTEGER
    FREIGN KEY (student_id) REFERENCES students(id),
    FREIGN KEY (course_id) REFERENCES courses(course_id)
)
''')

conn.commit()

while True:
    print("\n1. Додати нового студента")
    print("2. Показати список студентів")
    print("3. Додати новий курс")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію (1-7): ")

    if choice == "1":
        name = input("Введіть ім'я студента: ")
        age = int(input("Введіть вік студента: "))
        major = input("Введіть спеціальність студента: ")
        cursor.execute(
            "INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major)
        )
        conn.commit()
    elif choice == "2":
        cursor.execute('SELECT * FROM students')
        for student in cursor.fetchall():
            print(student)
    elif choice == "3":
        course_name = input("Введіть назву курсу: ")
        instructor = input("Введіть ім'я викладача: ")
        cursor.execute(
            "INSERT INTO courses (course_name, instructor) VALUES (?, ?)", (course_name, instructor)
        )
        conn.commit()
    elif choice == "4":
        cursor.execute('SELECT * FROM courses')
        for course in cursor.fetchall():
            print(course)
    elif choice == "5":
        student_id = int(input("Введіть ID студента: "))
        course_id = int(input("Введіть ID курсу: "))
        cursor.execute(
            "INSERT INTO student_courses (student_id, course_id) VALUES (?, ?)", (student_id, course_id)
        )
        conn.commit()
    elif choice == "6":
        course_id = int(input("Введіть ID курсу: "))
        cursor.execute('''
            SELECT *
            FROM students
            JOIN student_courses ON
                students.id = student_courses.student_id
            WHERE student_courses.course_id = ?
        ''', (course_id,))
        for student in cursor.fetchall():
            print(student)
    elif choice == "7":
        break
    else:
        print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")