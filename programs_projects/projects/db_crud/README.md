> ((.venv) )

deactivate
<!-- rm -rf .venv -->
python3 -m venv .venv  /  python3.12 -m venv .venv
source .venv/bin/activate

<!-- mysql-connector -->
pip install mysql-connector-python  
<!-- or -->
python -m pip install --no-cache-dir --force-reinstall mysql-connector-python
<!-- or -->
pip uninstall -y mysql-connector mysql-connector-python
pip install --no-cache-dir mysql-connector-python


<!-- old version mysql-connector-->
pip install "mysql-connector-python==9.1.0"

<!--  mysql-connector testing for cextention = true/false -->  
python -c "import mysql.connector; print(mysql.connector.__file__, mysql.connector.HAVE_CEXT)"  



<!-- active venv. -->
source /home/sandeepkumarmishra/skm-py/random_topics/programs_projects/projects/db_crud/.venv/bin/activate



<!-- ADD the data into DB for docker -->

docker exec -i database mysql -u root -proot CRUD < '/home/sandeepkumarmishra/Downloads/test_db-master/load_employees.dump'
docker exec -i database mysql -u root -proot CRUD < '/home/sandeepkumarmishra/Downloads/test_db-master/load_titles.dump'
docker exec -i database mysql -u root -proot CRUD < '/home/sandeepkumarmishra/Downloads/test_db-master/load_departments.dump'
docker exec -i database mysql -u root -proot CRUD < '/home/sandeepkumarmishra/Downloads/test_db-master/load_salaries.dump'
docker exec -i database mysql -u root -proot CRUD < '/home/sandeepkumarmishra/Downloads/test_db-master/load_dept_emp.dump'
docker exec -i database mysql -u root -proot CRUD < '/home/sandeepkumarmishra/Downloads/test_db-master/load_dept_manager.dump'


<!-- Install Streamlit -->
pip install streamlit

<!-- Test that the installation worked by launching the Streamlit Hello example app: -->
python -m streamlit hello

<!-- Run the Streamlit app -->
python -m streamlit run <file_name.py>



<!-- add to requirements for future reference -->
python -m pip freeze > requirements.txt