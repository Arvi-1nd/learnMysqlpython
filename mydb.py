import mysql.connector
database = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MySql@123",
    database="gfg"
)

cursor = database.cursor()
# INSERTING INTO DATABASE
student_record = """  CREATE TABLE STUDENT (
                                    NAME VARCHAR(20) NOT NULL,
                                    BRANCH VARCHAR(50),
                                    ROLL INT NOT NULL,
                                    SECTION VARCHAR(5),
                                    AGE INT
                                    )"""

cursor.execute(student_record)

database.close()

