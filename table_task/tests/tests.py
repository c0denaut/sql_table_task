from table_task import university
def test_clear_data(self):
    """Тест очистки данных"""
    university.clear_data()
    university.table_students_creating()
    university.table_courses_creating()
    university.table_student_courses_creating()
    university.table_students_adding()
    university.table_courses_adding()
    university.table_student_courses_adding()
    university.clear_data()

    students_count = university.sql_request("SELECT COUNT(*) FROM students", fetch=True)
    courses_count = university.sql_request("SELECT COUNT(*) FROM courses", fetch=True)
    student_courses_count = university.sql_request("SELECT COUNT(*) FROM student_courses", fetch=True)

    self.assert_equal(students_count[0][0], 0, "Таблица students очищена")
    self.assert_equal(courses_count[0][0], 0, "Таблица courses очищена")
    self.assert_equal(student_courses_count[0][0], 0, "Таблица student_courses очищена")

def test_data_insertion(self):
    """Тест вставки данных"""
    university.clear_data()
    university.table_students_creating()
    university.table_courses_creating()
    university.table_student_courses_creating()

    university.table_students_adding()
    university.table_courses_adding()
    university.table_student_courses_adding()

    students = university.sql_request("SELECT COUNT(*) FROM students", fetch=True)
    courses = university.sql_request("SELECT COUNT(*) FROM courses", fetch=True)
    student_courses = university.sql_request("SELECT COUNT(*) FROM student_courses", fetch=True)

    self.assert_equal(students[0][0], 4, "Добавлено 4 студента")
    self.assert_equal(courses[0][0], 2, "Добавлено 2 курса")
    self.assert_equal(student_courses[0][0], 4, "Добавлено 4 записи о курсах студентов")

if __name__ == "__main__":
    test_data_insertion()
    test_clear_data()