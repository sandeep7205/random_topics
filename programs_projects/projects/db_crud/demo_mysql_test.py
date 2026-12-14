
# custom files as module
import db_function

# uncomment 'database':'artcw_dev_db' for testing this file.

# ==============================================================================
# APPROACH 1: Manual / Traditional Way (Without 'with' blocks)
# - Note: Needs a fresh connection because Approach 1's 'with conn:' closed it
# - Returns raw tuples instead of dictionaries (default cursor behavior)
# - Hardcodes values directly in SQL (unsafe for user input)
# - Requires manual cursor.close() and conn.close() at the end
# ==============================================================================
conn = db_function.connect_to_db()  # Re-establish connection since the first 'with' block closed it

if conn:
    cursor = conn.cursor()

    # Executes raw query directly (returns results as tuples, not dicts)
    cursor.execute("SELECT * FROM users where id = 54 AND clinic_id = 8")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

    # Manually close both when finished (mandatory since 'with' is not used)
    cursor.close()
    conn.close()


# ==============================================================================
# APPROACH 2: Modern / Recommended Way (Using 'with' context managers)
# - Automatically closes cursor & connection when done (even if an error occurs)
# - Uses buffered=True & dictionary=True for readable dict outputs & safe fetching
# - Uses parameterized queries (%s) to prevent SQL injection
# ==============================================================================
conn = db_function.connect_to_db()

if conn:
    # The 'with' blocks guarantee both conn and cursor close automatically
    with conn:
        with conn.cursor(buffered=True, dictionary=True) as cursor:  
            # buffered=True: Loads query results into memory, allowing flexible fetching and early cursor closure.
            # dictionary=True: Returns query results as dictionaries instead of tuples (e.g., {'id': 54, 'name': 'John'}).

            # Use parameterized queries (%s) to prevent SQL injection
            query = "SELECT * FROM users where clinic_id = %s"
            value = tuple([2])  # convert the list into tuple
            cursor.execute(query, value)
            result = cursor.fetchall()
            print(result)

