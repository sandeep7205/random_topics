import streamlit as st
import db_function
from datetime import date, datetime, timedelta
import time
import math

conn = db_function.connect_to_db()
tomorrow = datetime.today().date() + timedelta(days=1)

st.title("Employee Manager")

tab1, tab2 = st.tabs(["Employee Lists", "Add Employee"])

with tab1:
    st.subheader("Employee Directory")
    page_size = 100
    table_slot = st.empty()
    if conn:
        try:
            with conn:
                with conn.cursor(buffered=True, dictionary=True) as cursor:

                    # 1. Count total rows to calculate num_pages
                    get_employee_count_query = "SELECT COUNT(emp_no) as total FROM employees;"
                    get_employee_count_result = db_function.fetchQuery(cursor, get_employee_count_query, fetch_type= "ROW")
                    total_rows = get_employee_count_result['total'] if get_employee_count_result  else 0
                    total_pages = max(1, math.ceil(total_rows / page_size))

                    # 2. Render st.pagination() and get the selected page (1-indexed)
                    page = st.pagination(num_pages=total_pages, key="emp_page")

                    # 3. Fetch only the rows for that page
                    offset = (page-1) * page_size
                    get_employee_query = "SELECT * FROM `employees` ORDER BY emp_no ASC LIMIT %s OFFSET %s;"
                    get_employee_value = (page_size, offset)
                    get_employee_result = db_function.fetchQuery(cursor, get_employee_query, get_employee_value)

                    # 4. Fill the table placeholder above the pagination bar
                    table_slot.dataframe(get_employee_result, use_container_width=True, hide_index=True)

        except db_function.mysql.connector.Error as err:
            st.error(f"Unable to load employee list: {err}")


with tab2:
    st.subheader("Add a New Employee")
    with st.form("add_employee_form", clear_on_submit=True):
        f_name = st.text_input("First Name", required=True, placeholder= "First Name")
        l_name = st.text_input("Last Name", required=True, placeholder= "Last Name")
        gender = st.selectbox("Gender", ["F", "M"], required=True, index=None, placeholder= "Select Gender")
        birth_date = st.date_input("Date of Birth", required=True, value=None, min_value=date(1940, 1, 1), max_value=date.today())
        hire_date = st.date_input("Hiring Date", value=tomorrow, required=True)
        salary = st.number_input("Salary", value=None, required=True, placeholder= "Salary")

        submitted = st.form_submit_button("Add Employee")

    if submitted:
        if not f_name or not l_name or gender is None or birth_date is None or hire_date is None or not salary:
            st.warning("Please fill in all required fields.")
        else:

            if conn:
                try:
                    with conn:
                        with conn.cursor(buffered=True, dictionary=True) as cursor:

                            f_name = f_name.title()
                            l_name = l_name.title()

                            data_employee = (f_name, l_name, hire_date, gender, birth_date)
                            pattern_employee = ", ".join(["%s"] * len(data_employee))
                            add_employee = f"INSERT INTO employees(first_name, last_name, hire_date, gender, birth_date) VALUES({pattern_employee})"
                            db_function.executeQuery(conn, cursor, add_employee, data_employee)
                            emp_no = cursor.lastrowid

                            data_salary = (emp_no, salary, tomorrow, date(9999, 1, 1))
                            pattern_salary = ", ".join(["%s"] * len(data_salary))
                            add_salary = f"INSERT INTO salaries(emp_no, salary, from_date, to_date) VALUES ({pattern_salary})"
                            db_function.executeQuery(conn, cursor, add_salary, data_salary)

                            st.success(f"Added {f_name} {l_name} (ID: {emp_no}) to the database!")
                            time.sleep(3)
                            st.rerun()
                            
                except db_function.mysql.connector.Error as err:
                    st.error(f"Could not save employee: {err}")