import sqlite3
DB = "quiz.db"

def make_table():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS questions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT, 
    option1 TEXT, 
    option2 TEXT, 
    option3 TEXT, 
    option4 TEXT, 
    correct_answer TEXT)
    ''')
    conn.commit()
    conn.close()

def insert_question():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM questions")
    c.executemany(
"INSERT INTO questions (question, option1, option2, option3, option4, correct_answer) VALUES (?, ?, ?, ?, ?, ?)", [
        ("print(2**3)", "8", "6", "4", "10", "8"),
        ("What is 2 + 2?", "3", "4", "5", "6", "4"),
        ("What is the largest ocean?", "Atlantic", "Indian", "Arctic", "Pacific", "Pacific"),
        ("Who wrote 'To Kill a Mockingbird'?", "Harper Lee", "Mark Twain", "Ernest Hemingway", "F. Scott Fitzgerald", "Harper Lee"),
        ("What is the chemical symbol for water?", "H2O", "O2", "CO2", "NaCl", "H2O")
    ]
    )
    conn.commit()
    conn.close()

def get_quizzes():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT id, name, description FROM quizzes')
    quizzes = c.fetchall()
    conn.close()
    return quizzes

def make_table_quiz():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS quizzes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT, 
    description TEXT)
    ''')
    conn.commit()
    conn.close()

def get_questions(id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT question, option1, option2, option3, option4, correct_answer FROM questions WHERE id = ?', (id,))
    questions = c.fetchall()
    conn.close()
    return questions

def insert_quiz():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO quizzes (name, description) VALUES (?, ?)", ("Python Quiz", "A quiz about Python programming."))
    conn.commit()
    conn.close()


conn = sqlite3.connect(DB)
c = conn.cursor()
c.execute('SELECT * FROM quizzes')
print(c.fetchall())
conn.close()