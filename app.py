from flask import Flask, request, render_template, session, redirect, url_for, send_from_directory
import Database3

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a real secret key
app.config['SECRET_KEY'] = 'your_secret_key'

@app.route('/')
def index():
    quizzes = Database3.get_quizzes()
    if 'username' in session:
        name = session['username']
    else:
        name = ''
    return render_template('index.html', quizzes=quizzes)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if Database3.check_login(username, password):
            session['username'] = username
            return redirect('/')
        else:
            return render_template('login.html', error='Invalid username or password')
    return render_template('login.html', error='')

@app.route('/logout')
def logout():
    session['username'] = ''
    session['score'] = 0
    session['number'] = 0
    if 'quiz_id' in session:
        session.pop('quiz_id')
    return redirect('/')
@app.route('/about')
def about():
    return '<h1>About</h1><p>Quiz application made with Algonove class.</p>'


@app.route('/start', methods=['POST'])
def start_quiz():
    quiz_id = request.form.get('quiz_id', type=int)
    if is_logged_in() == False:
        return redirect('/login')

    session['quiz_id'] = quiz_id
    session['number'] = 0
    session['score'] = 0
    return redirect(url_for('test'))


@app.route('/test', methods=['GET', 'POST'])
def test():
    quiz_id = session.get('quiz_id')
    number = session.get('number', 0)
    score = session.get('score', 0)

    if quiz_id is None:
        return redirect(url_for('index'))

    questions = Database3.get_questions(quiz_id)
    total = len(questions)

    if request.method == 'POST' and number < total:
        if request.form.get('answer') == questions[number][1]:
            score += 1

        number += 1
        session['score'] = score
        session['number'] = number
        return redirect(url_for('test'))

    question, options = None, []
    if number < total:
        question = questions[number][0]
        options = list(questions[number][1:])

    return render_template(
        'quiz.html',
        quiz_id=quiz_id,
        number=number,
        score=score,
        question=question,
        options=options,
        total=total,
    )


@app.route('/quiz/<int:quiz_id>')
def quiz(quiz_id):
    session['quiz_id'] = quiz_id
    session['number'] = 0
    session['score'] = 0
    return redirect(url_for('test'))

@app.route('/<path:filename>')
def send_js(filename):
    return send_from_directory('', filename)

@app.route('/style.css')
def stylesheet():
    return send_from_directory('.', 'style.css')

def is_logged_in():
    if 'username' in session:
        if session['username'] != '':
            return True
    return False

app.run(debug=True)