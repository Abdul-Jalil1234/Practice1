import sqlite3

class DatabaseManager:
    """Handles all SQLite operations for the medical records."""
    def __init__(self, db_name="pathocheck_patients_records.db"):
        self.db_name = db_name
        #self.init_db()

    def init_db(self):
        """Initializes the SQLite database and creates the table."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS patients 
                              (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                               name TEXT, age REAL, weight REAL, 
                               temp REAL, illness TEXT, prescription TEXT)''')
            conn.commit()

    def save_record(self, name, age, weight, temp, illness, prescription):
        """Saves a new patient record into the SQLite database."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''INSERT INTO patients (name, age, weight, temp, illness, prescription) 
                              VALUES (?, ?, ?, ?, ?, ?)''', (name.upper(), age, weight, temp, illness, prescription))
            conn.commit()
            print("\n[DATABASE] Record successfully saved to pathocheck_patients_records.db.")

    def view_records(self):
        """Retrieves and displays all saved records."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM patients ORDER BY id")
            rows = cursor.fetchall()
            print(f"\n{'ID':<4} | {'Patient Name':^15} | {'Age':<7} | {'Diagnosis':^18} | {'prescription':^70} | {'Temp':<6} | {'weight':<6}")
            print("-" * 140)
            for row in rows:
                print(f"{row[0]:<4} | {row[1]:<15} | {row[2]:<4}YRS | {row[5]:<18} | {row[6]:<70} | {row[4]:<4}°C | {row[3]:<4}")





