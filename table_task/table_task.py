import sqlite3
class university:

    def __init__(self):
        pass

    @staticmethod
    def table_students_creating():
        """Происходит создание таблицы students"""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            sqlite_create_table_query = '''CREATE TABLE IF NOT EXISTS students (
                                        id INTEGER PRIMARY KEY,
                                        name TEXT NOT NULL,
                                        surname text NOT NULL,
                                        age INTEGER NOT NULL,
                                        city TEXT NOT NULL);'''

            cursor = sqlite_connection.cursor()
            print("База данных подключена к SQLite")
            cursor.execute(sqlite_create_table_query)
            sqlite_connection.commit()
            print("Таблица SQLite создана")
            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def table_courses_creating():
        """Происходит создание таблицы courses"""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            sqlite_create_table_query = '''CREATE TABLE IF NOT EXISTS courses (
                                        id INTEGER PRIMARY KEY,
                                        name TEXT NOT NULL,
                                        time_start TEXT NOT NULL,
                                        time_end TEXT NOT NULL);'''

            cursor = sqlite_connection.cursor()
            print("База данных подключена к SQLite")
            cursor.execute(sqlite_create_table_query)
            sqlite_connection.commit()
            print("Таблица SQLite создана")

            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def table_student_courses_creating():
        """Происходит создание таблицы student_courses"""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            sqlite_create_table_query = '''CREATE TABLE IF NOT EXISTS student_courses (
                                            student_id INTEGER NOT NULL,
                                            course_id INTEGER NOT NULL);'''

            cursor = sqlite_connection.cursor()
            print("База данных подключена к SQLite")
            cursor.execute(sqlite_create_table_query)
            sqlite_connection.commit()
            print("Таблица SQLite создана")

            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def table_courses_adding():
        """Добавляет данные в таблицу courses."""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            sqlite_add_query = """INSERT OR IGNORE INTO courses
                                      (id, name, time_start, time_end)  
                                      VALUES  
                                      (1, 'python', '21.07.21', '21.08.21'),
                                      (2, 'java', '13.07.21', '16.08.21')"""

            cursor = sqlite_connection.cursor()
            print("База данных подключена к SQLite")
            cursor.execute(sqlite_add_query)
            sqlite_connection.commit()
            print("Таблица SQLite создана")

            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def table_students_adding():
        """Добавляет данные в таблицу students."""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            sqlite_add_query = """INSERT OR IGNORE INTO students
                                      (id, name, surname, age, city)  
                                      VALUES  
                                      (1, 'Max', 'Brooks', 24, 'Spb'),
                                      (2, 'John', 'Stones', 15, 'Spb'),
                                      (3, 'Andy', 'Wings', 45, 'Manhester'),
                                      (4, 'Kate', 'Brooks', 34, 'Spb')"""

            cursor = sqlite_connection.cursor()
            print("База данных подключена к SQLite")
            cursor.execute(sqlite_add_query)
            sqlite_connection.commit()
            print("Таблица SQLite создана")

            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def table_student_courses_adding():
        """Добавляет данные в таблицу student_courses."""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            sqlite_add_query = """INSERT OR IGNORE INTO student_courses
                                      (student_id, course_id)  
                                      VALUES  
                                      (1, 1),
                                      (2, 1),
                                      (3, 1),
                                      (4, 2)"""

            cursor = sqlite_connection.cursor()
            print("База данных подключена к SQLite")
            cursor.execute(sqlite_add_query)
            sqlite_connection.commit()
            print("Таблица SQLite создана")

            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def task1():
        """Происходит выполнение запроса 1 (студенты старше 30 лет)."""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            cursor = sqlite_connection.cursor()
            print("1. Студенты старше 30 лет:")
            task1 = "SELECT * FROM students WHERE age > 30;"
            cursor.execute(task1)
            tables = cursor.fetchall()
            for row in tables:
                print(row)
            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def task2():
        """Происходит выполнение запроса 2 (студенты, записанные на курс python)."""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            cursor = sqlite_connection.cursor()
            print("2. Студенты на курсе python:")
            task2 = """
                    SELECT s.* 
                    FROM students s
                    JOIN student_courses sc ON s.id = sc.student_id
                    JOIN courses c ON sc.course_id = c.id
                    WHERE c.name = 'python';
                    """
            cursor.execute(task2)
            tables = cursor.fetchall()
            for row in tables:
                print(row)
            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def task3():
        """Происходит выполнение запроса 3 (студенты, записанные на курс python из Spb)."""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            cursor = sqlite_connection.cursor()
            print("3. Студенты, записанные на курс python из Spb:")
            task3 = """
                    SELECT s.* 
                    FROM students s
                    JOIN student_courses sc ON s.id = sc.student_id
                    JOIN courses c ON sc.course_id = c.id
                    WHERE c.name = 'python' AND s.city = 'Spb';
                    """
            cursor.execute(task3)
            tables = cursor.fetchall()
            for row in tables:
                print(row)
            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при подключении к sqlite", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def clear_data():
        """Происходит очищение всех таблиц."""
        try:
            sqlite_connection = sqlite3.connect('university.db')
            cursor = sqlite_connection.cursor()

            cursor.execute("DELETE FROM students")
            cursor.execute("DELETE FROM courses")
            cursor.execute("DELETE FROM student_courses")

            sqlite_connection.commit()
            cursor.close()

        except sqlite3.Error as error:
            print("Ошибка при очистке данных:", error)
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")


    @staticmethod
    def sql_request(request, fetch=False):
        """
        Выполняет произвольный SQL запрос к базе данных.
        Переменные на вход:
        request: SQL запрос для выполнения
        fetch:  Если True, возвращает результаты запроса.
                Если False, выполняет запрос без возврата данных.
        """
        try:
            sqlite_connection = sqlite3.connect('university.db')
            cursor = sqlite_connection.cursor()
            cursor.execute(request)
            sqlite_connection.commit()
            if fetch:
                result = cursor.fetchall()
                cursor.close()
                return result
            else:
                cursor.close()
                return None

        except sqlite3.Error as error:
            print(f"Ошибка при выполнении запроса: {error}")
            raise
        finally:
            if (sqlite_connection):
                sqlite_connection.close()
                print("Соединение с SQLite закрыто")