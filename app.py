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

@app.route('/start', methods=['POST'])
def start_quiz():
    quiz_id = int(request.form.get('quiz_id'))
    session['quiz_id'] = quiz_id
    session['number'] = 0
    session['score'] = 0
    return redirect(url_for('test'))

@app.route('/test')
def test():
    quiz_id = session.get('quiz_id')
    number = session.get('number')
    score = session.get('score')
    return render_template('test.html', quiz_id=quiz_id, number=number, score=score)

@app.route('/quiz/<int:quiz_id>')
def quiz(quiz_id):
    questions = Database2.get_questions(quiz_id)
    return render_template('quiz.html', questions=questions, quiz_id=quiz_id)
app.run(debug=True)