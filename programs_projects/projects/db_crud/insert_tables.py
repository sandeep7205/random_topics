# custom files as module
import db_function

conn = db_function.connect_to_db()  # Establish DB connection




TABLES = {}

TABLES['employees'] = (
 "CREATE TABLE `employees` ("
 " `emp_no` int(11) NOT NULL AUTO_INCREMENT,"
 " `birth_date` date NOT NULL,"
 " `first_name` varchar(14) NOT NULL,"
 " `last_name` varchar(16) NOT NULL,"
 " `gender` enum('M','F') NOT NULL,"
 " `hire_date` date NOT NULL,"
 " PRIMARY KEY (`emp_no`)"
 ") ENGINE=InnoDB")

TABLES['departments'] = (
 "CREATE TABLE `departments` ("
 " `dept_no` char(4) NOT NULL,"
 " `dept_name` varchar(40) NOT NULL,"
 " PRIMARY KEY (`dept_no`), UNIQUE KEY `dept_name` (`dept_name`)"
 ") ENGINE=InnoDB")

TABLES['salaries'] = (
 "CREATE TABLE `salaries` ("
 " `emp_no` int(11) NOT NULL,"
 " `salary` int(11) NOT NULL,"
 " `from_date` date NOT NULL,"
 " `to_date` date NOT NULL,"
 " PRIMARY KEY (`emp_no`,`from_date`), KEY `emp_no` (`emp_no`),"
 " CONSTRAINT `salaries_ibfk_1` FOREIGN KEY (`emp_no`) "
 " REFERENCES `employees` (`emp_no`) ON DELETE CASCADE"
 ") ENGINE=InnoDB")

TABLES['dept_emp'] = (
 "CREATE TABLE `dept_emp` ("
 " `emp_no` int(11) NOT NULL,"
 " `dept_no` char(4) NOT NULL,"
 " `from_date` date NOT NULL,"
 " `to_date` date NOT NULL,"
 " PRIMARY KEY (`emp_no`,`dept_no`), KEY `emp_no` (`emp_no`),"
 " KEY `dept_no` (`dept_no`),"
 " CONSTRAINT `dept_emp_ibfk_1` FOREIGN KEY (`emp_no`) "
 " REFERENCES `employees` (`emp_no`) ON DELETE CASCADE,"
 " CONSTRAINT `dept_emp_ibfk_2` FOREIGN KEY (`dept_no`) "
 " REFERENCES `departments` (`dept_no`) ON DELETE CASCADE"
 ") ENGINE=InnoDB")

TABLES['dept_manager'] = (
 " CREATE TABLE `dept_manager` ("
 " `emp_no` int(11) NOT NULL,"
 " `dept_no` char(4) NOT NULL,"
 " `from_date` date NOT NULL,"
 " `to_date` date NOT NULL,"
 " PRIMARY KEY (`emp_no`,`dept_no`),"
 " KEY `emp_no` (`emp_no`),"
 " KEY `dept_no` (`dept_no`),"
 " CONSTRAINT `dept_manager_ibfk_1` FOREIGN KEY (`emp_no`) "
 " REFERENCES `employees` (`emp_no`) ON DELETE CASCADE,"
 " CONSTRAINT `dept_manager_ibfk_2` FOREIGN KEY (`dept_no`) "
 " REFERENCES `departments` (`dept_no`) ON DELETE CASCADE"
 ") ENGINE=InnoDB")

TABLES['titles'] = (
 "CREATE TABLE `titles` ("
 " `emp_no` int(11) NOT NULL,"
 " `title` varchar(50) NOT NULL,"
 " `from_date` date NOT NULL,"
 " `to_date` date DEFAULT NULL,"
 " PRIMARY KEY (`emp_no`,`title`,`from_date`), KEY `emp_no` (`emp_no`),"
 " CONSTRAINT `titles_ibfk_1` FOREIGN KEY (`emp_no`)"
 " REFERENCES `employees` (`emp_no`) ON DELETE CASCADE"
 ") ENGINE=InnoDB")

if conn:
    with conn:
        with conn.cursor(buffered=True, dictionary=True) as cursor:
            db_function.create_table(cursor, TABLES)
            


