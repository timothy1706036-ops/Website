from flask import Flask, request, render_template, session, redirect, url_for
import Database2

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a real secret key
app.config['SECRET_KEY'] = 'your_secret_key'

@app.route('/')
def index():
    quizzes = Database2.get_quizzes()
    return render_template('index.html', quizzes=quizzes)

@app.route('/about')
def about():
    return '<h1>About</h1><p>Quiz application made with Algonove class.</p>'

@app.route('/quiz/<int:quiz_id>')
def quiz(quiz_id):
    questions = Database2.get_questions(quiz_id)
    return render_template('quiz.html', questions=questions, quiz_id=quiz_id)
app.run(debug=True)