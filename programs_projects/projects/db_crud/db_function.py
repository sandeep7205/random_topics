import logging
import time
import mysql.connector
from mysql.connector import errorcode

# custom files as module 
import config


# set up logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False  # Prevents duplicate logs from parent/Streamlit loggers
logger.handlers.clear() # Clear any handlers added during previous Streamlit reruns
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# Log to console
handler = logging.StreamHandler()
handler.setFormatter(formatter)
logger.addHandler(handler)

# Log to File
file_handler = logging.FileHandler("logs/cpy-error.log")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


# DB connection
def connect_to_db(attempts=3, delay=2):
    attempt = 1
    # Implement a reconnection routine
    while attempt < attempts + 1:
        try:
            conn = mysql.connector.connect(**config.db_config)
            if conn and conn.is_connected():
                return conn
            else:
                logger.info("Unable to Coonect to DB")
        except (mysql.connector.Error, IOError) as err:

            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:  
                # MySQL Error 1045: Connection denied due to incorrect credentials or access permissions.
                logger.info("Something is wrong with your user name or password")
                return None
            elif err.errno == errorcode.ER_BAD_DB_ERROR: 
                # MySQL Error 1049: The specified database does not exist.
                logger.info("Database does not exist")
                return None
            else: 
                if (attempts is attempt):
                    # Attempts to reconnect failed; returning None
                    logger.info("Failed to connect, exiting without a connection: %s", err)
                    return None
                logger.info("Connection failed: %s. Retrying (%d/%d)...", err, attempt, (attempts-1))
                # progressive reconnect delay
                time.sleep(delay ** attempt)
                attempt += 1
    return None



# Table Creation
def create_table(cursor={}, tables={}):
    if not cursor:
        logger.info("Something is wrong with your DB connection")
    elif not tables:
        logger.info("Invalid input for DB Tables creation: ", tables)
        return None
    else:
        for table_name in tables:
            table_description = tables[table_name]
            try:
                logger.info("Creating table '{}': ".format(table_name))
                cursor.execute(table_description)
            except mysql.connector.Error as err:
                if err.errno == errorcode.ER_TABLE_EXISTS_ERROR:
                    logger.info("'{}': Table already exists.".format(table_name))
                else:
                    logger.info(err.msg)
            else:
                logger.info("'{}': Table created successfully.".format(table_name))
    return None

    


# Insert Data
def executeQuery(conn=None, cursor=None, query="", value=None):
    if conn is None:
        logger.error("Something is wrong with your DB connection")
        raise ValueError("Database connection is None")
    if cursor is None:
        logger.error("Something is wrong with your DB cursor")
        raise ValueError("Database cursor is None")
    if not query or not query.strip():
        logger.error(f"Invalid Query: {query}")
        raise ValueError("SQL query cannot be empty")
    if not value:
        logger.error(f"Invalid Value: {value}")
        raise ValueError("Input Value cannot be empty")
    try:
        cursor.execute(query, value)
        # Make sure data is committed to the database
        conn.commit()
        # cursor._connection.commit()  # Commits using the cursor's underlying connection
    except mysql.connector.Error as err:
        # Logs the exact SQL query, values, and full traceback to your log file
        logger.exception(f"Query failed: {query} | Values: {value}")
        raise  # Re-raises the error so Streamlit catches it and avoids showing st.success()
    return None


# Get Data
def fetchQuery(cursor=None, query="", value=None, fetch_type="ARRAY"):
    if cursor is None:
        logger.error("Something is wrong with your DB cursor/connection")
        raise ValueError("Database cursor is None")
    if not query or not query.strip():
        logger.error(f"Invalid Query: {query}")
        raise ValueError("SQL query cannot be empty")
    try:
        if value is not None:
            cursor.execute(query, value)
        else:
            cursor.execute(query)

        if fetch_type.upper() == "ARRAY":
            return cursor.fetchall()
        elif fetch_type.upper() == "ROW":
            return cursor.fetchone()
        else:
            raise ValueError(f"Unsupported fetch_type: {fetch_type}. Use 'ARRAY' or 'ROW'.")

    except mysql.connector.Error:
        # Logs the exact SQL query, values, and full traceback to your log file
        logger.exception(f"Query failed: {query} | Values: {value}")
        raise  # Re-raises the error so Streamlit catches it cleanly


























# import mysql.connector
# from mysql.connector import errorcode
# # creating a connection to the database

# config = {
#     'host':'172.17.0.1', 
#     'port':1234,
#     'user':'root', 
#     'password':'root', 
#     'database':'CRUD',
#     'raise_on_warnings': True # forces mysql-connector-python to raise an exception whenever a query succeeds with a MySQL warning.
# }




# try:
#     # creates a database cursor object from an active database connection, acting as a bridge to execute SQL queries and retrieve results row by row
#     conn = mysql.connector.connect(**config)
# except mysql.connector.Error as error:
#     if error.errno == errorcode.ER_ACCESS_DENIED_ERROR:  # (MySQL Error 1045) occurs when MySQL rejects your Python connection due to invalid credentials, host restrictions, or an authentication plugin mismatch
#         print("Something is wrong with your user name or password")
#     elif error.errno == errorcode.ER_BAD_DB_ERROR: # (MySQL Error 1049) means the database name specified in your Python connection string does not exist on the MySQL server
#          print("Database does not exist")
#     else:
#         print(f"ERROR: {error}")
# else:
#     print(conn)
#     conn.close()
