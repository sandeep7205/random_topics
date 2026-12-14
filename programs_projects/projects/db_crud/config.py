db_config = {
    'host':'172.17.0.1', 
    'port':1234,
    'user':'root', 
    'password':'root', 
    # 'database':'artcw_dev_db',
    'database':'CRUD',
    'raise_on_warnings': True, # forces mysql-connector-python to raise an exception whenever a query succeeds with a MySQL warning.
    'use_pure' : False  # meaning the C extension is used. If the C extension is not available on the system then use_pure defaults to True.
}
