import sqlite3
import json

DB_PATH = "C:\\VSCode\\AISA Project\\quiz_generator\\backend\\your_database.db"  # Update this path

conn = sqlite3.connect("C:\\VSCode\\AISA Project\\quiz_generator\\quiz_data.db")
cursor = conn.cursor()

try:
    cursor.execute('PRAGMA foreign_keys=off;')
    cursor.execute('BEGIN TRANSACTION;')

    # Create quiz_submissions table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quiz_submissions (
            submission_id INTEGER PRIMARY KEY AUTOINCREMENT,
            quiz_id TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            user_answers TEXT NOT NULL,
            quiz_results TEXT NOT NULL,
            FOREIGN KEY (quiz_id) REFERENCES quizzes (quiz_id)
        )
    ''')

    # Handle migration for the quizzes table (if it exists and needs alteration)
    # Check if quizzes_old exists from a previous migration attempt
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='quizzes_old';")
    if cursor.fetchone():
        cursor.execute('DROP TABLE quizzes_old;') # Clean up if previous migration failed mid-way

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='quizzes';")
    if cursor.fetchone(): # If quizzes table exists, alter it
        cursor.execute('ALTER TABLE quizzes RENAME TO quizzes_old;')

        cursor.execute('''
            CREATE TABLE quizzes (
                quiz_id TEXT PRIMARY KEY,
                document_ids TEXT NOT NULL,
                quiz_type TEXT NOT NULL,
                num_questions INTEGER NOT NULL,
                quiz_data TEXT NOT NULL
            )
        ''')

        cursor.execute('''
            INSERT INTO quizzes (quiz_id, document_ids, quiz_type, num_questions, quiz_data)
            SELECT quiz_id, document_ids, quiz_type, num_questions, quiz_data
            FROM quizzes_old
        ''')

        cursor.execute('DROP TABLE quizzes_old;')
    else: # If quizzes table does not exist, create it
        cursor.execute('''
            CREATE TABLE quizzes (
                quiz_id TEXT PRIMARY KEY,
                document_ids TEXT NOT NULL,
                quiz_type TEXT NOT NULL,
                num_questions INTEGER NOT NULL,
                quiz_data TEXT NOT NULL
            )
        ''')


    cursor.execute('COMMIT;')
    cursor.execute('PRAGMA foreign_keys=on;')

    print("Database migration completed successfully.")
except sqlite3.Error as e:
    cursor.execute('ROLLBACK;')
    print(f"Database migration failed: {e}")
finally:
    conn.close()
