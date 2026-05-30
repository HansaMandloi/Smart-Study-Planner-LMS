from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "mysecretkey"

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="OUR_MYSQL_PASSWORD",
        database="studyplanner"
    )

# HOME
@app.route('/')
def home():
    return render_template('index.html')

# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session['user'] = user['name']
            session['user_id'] = user['id']
            return redirect('/dashboard')
        else:
            return "Invalid Login!"

    return render_template('login.html')


# DASHBOARD
@app.route('/dashboard')
def dashboard():

    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Total Courses
    cursor.execute(
        "SELECT COUNT(*) AS total FROM courses WHERE user_id=%s",
        (session['user_id'],)
    )
    total_courses = cursor.fetchone()['total']

    # Total Instructors
    cursor.execute(
        """
        SELECT COUNT(DISTINCT instructor) AS total
        FROM courses
        WHERE user_id=%s
        """,
        (session['user_id'],)
    )
    total_instructors = cursor.fetchone()['total']

    # Recent Courses
    cursor.execute(
        """
        SELECT *
        FROM courses
        WHERE user_id=%s
        ORDER BY id DESC
        LIMIT 5
        """,
        (session['user_id'],)
    )

    recent_courses = cursor.fetchall()

    conn.close()

    return render_template(
        'dashboard.html',
        user=session['user'],
        total_courses=total_courses,
        total_instructors=total_instructors,
        recent_courses=recent_courses
    )

# LOGOUT
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

# COURSES
@app.route('/courses')
def courses():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
    "SELECT * FROM courses WHERE user_id=%s",
    (session['user_id'],)
)
    course_list = cursor.fetchall()

    conn.close()

    return render_template('courses.html', courses=course_list)

# ADD COURCES
@app.route('/add_course', methods=['GET', 'POST'])
def add_course():

    if request.method == 'POST':

        course_name = request.form['course_name']
        instructor = request.form['instructor']
        duration = request.form['duration']

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
         """
         INSERT INTO courses(course_name, instructor, duration, user_id)
         VALUES(%s,%s,%s,%s)
         """,
        (
             course_name,
            instructor,
            duration,
            session['user_id']
         )
)

        conn.commit()
        conn.close()

        return redirect('/courses')

    return render_template('add_course.html')

# DELETE COURSES
@app.route('/delete_course/<int:id>')
def delete_course(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM courses WHERE id=%s", (id,))

    conn.commit()
    conn.close()

    return redirect('/courses')

@app.route('/edit_course/<int:id>', methods=['GET', 'POST'])
def edit_course(id):

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':

        course_name = request.form['course_name']
        instructor = request.form['instructor']
        duration = request.form['duration']

        cursor.execute(
            """
            UPDATE courses
            SET course_name=%s,
                instructor=%s,
                duration=%s
            WHERE id=%s
            """,
            (course_name, instructor, duration, id)
        )

        conn.commit()
        conn.close()

        return redirect('/courses')

    cursor.execute(
        "SELECT * FROM courses WHERE id=%s",
        (id,)
    )

    course = cursor.fetchone()

    conn.close()

    return render_template(
        'edit_course.html',
        course=course
    )

if __name__ == '__main__':
    app.run(debug=True)
