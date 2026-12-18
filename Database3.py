"""
============================================================
BONUS - Login: database.py (Lesson 4 + a users table)
============================================================
This is database.py from Lesson 4, PLUS one table: 'users'.
The 'quizzes' and 'questions' tables are not changed at all.

Its original contents (from Lesson 4):
============================================================
LESSON 4 - Relationships & JOIN
============================================================
IMPORTANT: the tables from Lesson 3 are NOT torn down. Their
contents are not deleted and their structure is not replaced.
All we do is add:

  1. FOREIGN KEY   -> state the questions -> quizzes relationship
  2. JOIN          -> read both tables together as one result
  3. get_quizzes(), get_questions(), add_question()
                   -> the functions the web app uses from Lesson 5 on

After this lesson database.py is FROZEN. Lessons 5, 6, 7, and 8
simply write  import database  and call its functions. The database
code is never rewritten again.

Run it:  python database.py
============================================================
"""
import os
import sqlite3

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quiz3.db")


def create_tables():
    """CREATE TABLE: make both tables if they do not exist yet."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    # Table 1: the list of quizzes
    c.execute("""CREATE TABLE IF NOT EXISTS quizzes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        description TEXT
    )""")

    # Table 2: the questions. The quiz_id column says which quiz owns it.
    c.execute("""CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quiz_id INTEGER,
        question TEXT,
        correct TEXT,
        wrong1 TEXT,
        wrong2 TEXT,
        wrong3 TEXT,
        FOREIGN KEY (quiz_id) REFERENCES quizzes(id)   -- NEW in Lesson 4
    )""")

    # NEW (bonus): a users table for logging in.
    # The quizzes & questions tables above are untouched.
    c.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )""")

    conn.commit()
    conn.close()
    print("[OK] 3 tables ready: quizzes + questions + users.")


def fill_data():
    """INSERT: put in 2 quizzes + 10 questions. Use '?' to stay safe."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    # Check first: if there is data already, do not add it again (no doubles).
    c.execute("SELECT COUNT(*) FROM quizzes")
    if c.fetchone()[0] > 0:
        print("[i] Data already exists, nothing added.")
        conn.close()
        return

    # --- Quiz 1: Python ---
    c.execute("INSERT INTO quizzes (name, description) VALUES (?, ?)",
              ("Python Basics", "Basic Python programming questions"))
    pid = c.lastrowid   # the id of the quiz we just created

    c.executemany(
        "INSERT INTO questions (quiz_id, question, correct, wrong1, wrong2, wrong3) VALUES (?,?,?,?,?,?)",
        [
            (pid, "What does print(2**3) output?", "8", "6", "9", "12"),
            (pid, "What is the data type of True?", "bool", "int", "str", "list"),
            (pid, "Which function reads user input?", "input()", "print()", "len()", "range()"),
            (pid, "Which symbol starts a Python comment?", "#", "//", "<!--", "/*"),
            (pid, "What is a list?", "A collection of data", "A number type", "A function", "A string"),
        ])

    # --- Quiz 2: Web ---
    c.execute("INSERT INTO quizzes (name, description) VALUES (?, ?)",
              ("Web Basics", "Questions on HTML, CSS, and Flask"))
    wid = c.lastrowid

    c.executemany(
        "INSERT INTO questions (quiz_id, question, correct, wrong1, wrong2, wrong3) VALUES (?,?,?,?,?,?)",
        [
            (wid, "What does HTML stand for?", "HyperText Markup Language", "High Tech Modern", "Home Tool ML", "Hyper Transfer ML"),
            (wid, "What is CSS used for?", "Styling pages", "Databases", "Servers", "Security"),
            (wid, "Which tag makes a paragraph in HTML?", "<p>", "<h1>", "<div>", "<br>"),
            (wid, "What is Flask?", "A Python web framework", "A database", "A game engine", "A text editor"),
            (wid, "What does SQL stand for?", "Structured Query Language", "Simple Query", "System Query", "Server Query"),
        ])

    # NEW (bonus): 2 sample users to practise logging in.
    c.executemany("INSERT INTO users (username, password) VALUES (?,?)",
                  [("budi", "1234"), ("siti", "algonova")])

    conn.commit()
    conn.close()
    print("[OK] 2 quizzes + 10 questions + 2 users inserted.")


def show_quizzes():
    """SELECT: read the quizzes table."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT id, name FROM quizzes ORDER BY id")
    print("\n--- Quiz list ---")
    for row in c.fetchall():
        print(f"  [{row[0]}] {row[1]}")
    conn.close()


def show_questions():
    """SELECT + ORDER BY: read every question."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT id, quiz_id, question FROM questions ORDER BY id")
    print("\n--- All questions ---")
    for row in c.fetchall():
        print(f"  [{row[0]}] (quiz {row[1]}) {row[2]}")
    conn.close()


def search(word):
    """SELECT ... WHERE ... LIKE: find questions containing a word."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT question FROM questions WHERE question LIKE ?", (f"%{word}%",))
    print(f"\n--- Questions containing '{word}' ---")
    for row in c.fetchall():
        print(f"  {row[0]}")
    conn.close()


def update_question(question_id, new_text):
    """UPDATE: change a question's text by id. Reused in Lesson 6."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("UPDATE questions SET question = ? WHERE id = ?", (new_text, question_id))
    conn.commit()
    conn.close()
    print(f"[OK] Question id {question_id} updated.")


def delete_question(question_id):
    """DELETE: remove a question by id. Reused in Lesson 6."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("DELETE FROM questions WHERE id = ?", (question_id,))
    conn.commit()
    conn.close()
    print(f"[OK] Question id {question_id} deleted.")


# ============================================================
# NEW IN LESSON 4
# ============================================================

def show_join():
    """JOIN: combine questions + quizzes so we see each question's quiz name.

    Without JOIN we only get the quiz_id number (1, 2).
    With JOIN we get its name ("Python Basics").
    """
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""SELECT quizzes.name, questions.question
                 FROM questions
                 JOIN quizzes ON questions.quiz_id = quizzes.id
                 ORDER BY quizzes.id, questions.id""")
    print("\n--- All questions + quiz name (JOIN) ---")
    for row in c.fetchall():
        print(f"  [{row[0]}] {row[1]}")
    conn.close()


def count_questions_per_quiz():
    """JOIN + GROUP BY: how many questions each quiz owns."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""SELECT quizzes.name, COUNT(questions.id)
                 FROM quizzes
                 JOIN questions ON questions.quiz_id = quizzes.id
                 GROUP BY quizzes.id""")
    print("\n--- Questions per quiz ---")
    for row in c.fetchall():
        print(f"  {row[0]}: {row[1]} questions")
    conn.close()


# --- the functions below are the ones the web app uses (Lessons 5-8) ---

def get_quizzes():
    """Fetch the quiz list. Used by the home page in Lessons 5-8."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT id, name, description FROM quizzes ORDER BY id")
    result = c.fetchall()
    conn.close()
    return result


def get_questions(quiz_id):
    """Fetch every question owned by one quiz. Used in Lessons 5-8."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""SELECT question, correct, wrong1, wrong2, wrong3
                 FROM questions WHERE quiz_id = ? ORDER BY id""", (quiz_id,))
    result = c.fetchall()
    conn.close()
    return result


def add_question(quiz_id, question, correct, wrong1, wrong2, wrong3):
    """INSERT one new question. Used by the /add-question page in Lesson 6."""
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""INSERT INTO questions (quiz_id, question, correct, wrong1, wrong2, wrong3)
                 VALUES (?,?,?,?,?,?)""",
              (quiz_id, question, correct, wrong1, wrong2, wrong3))
    conn.commit()
    conn.close()
    print(f"[OK] New question added to quiz {quiz_id}.")


# ============================================================
# NEW (BONUS): LOGIN
# ============================================================

def check_login(username, password):
    """Find a user whose username AND password both match.

    Returns True if found, False if not found.
    Notice: we use '?' twice, instead of gluing text into the SQL.
    """
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT id FROM users WHERE username = ? AND password = ?",
              (username, password))
    result = c.fetchone()
    conn.close()

    # fetchone() gives None when nothing matched.
    if result == None:
        return False
    else:
        return True


def get_users():
    """Fetch every user.

    Used to DEMONSTRATE to students that passwords are stored as-is.
    See the warning section in README.
    """
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT id, username, password FROM users ORDER BY id")
    result = c.fetchall()
    conn.close()
    return result


if __name__ == "__main__":
    create_tables()
    fill_data()
    show_join()
    count_questions_per_quiz()

    print("\n--- Testing the functions used in Lessons 5-8 ---")
    print("  get_quizzes() ->", get_quizzes())
    print("  get_questions(1) ->", len(get_questions(1)), "questions")

    print("\n--- User list (BONUS) ---")
    for row in get_users():
        print(f"  [{row[0]}] {row[1]} / {row[2]}")

    print("\n--- Testing check_login() ---")
    print("  budi / 1234    ->", check_login("budi", "1234"))
    print("  budi / wrong   ->", check_login("budi", "wrong"))
    print("  ghost / 1234   ->", check_login("ghost", "1234"))
