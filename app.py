from flask import Flask, request, redirect, render_template, session

from db_config import get_database_connection

app = Flask(__name__)

app.secret_key = "students_task_manager"  

#Login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Create database connection
        connection = get_database_connection()

        # Create cursor object
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT * FROM users
            WHERE username = %s AND password = %s
        """

        cursor.execute(query, (username, password))
        user = cursor.fetchone()

        cursor.close()
        connection.close()

        # Check if user is authenticated
        if user:
            session['user_id'] = user['user_id']
            session['full_name'] = user['full_name']

            # if user present in session redirect to the dashboard
            return redirect('/')

        return render_template(
            'login.html',
            error='Invalid Username or Password'
        )

    return render_template(
        'login.html',
        error=None
    )

# Logout page
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# dashboard (home page)
@app.route("/")
def home():
    if 'user_id' not in session:
        return redirect('/login')

    connection = get_database_connection()

    cursor = connection.cursor()
    #---------------------------------------------
    # Total Students
    #---------------------------------------------
    cursor.execute("SELECT COUNT(*) FROM student")
    total_student = cursor.fetchone()[0]

    #---------------------------------------------
    # Total Tasks
    #---------------------------------------------
    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    #---------------------------------------------
    # Total Attendance
    #---------------------------------------------
    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_attendance = cursor.fetchone()[0]
    #---------------------------------------------
    #Total assignements 
    #---------------------------------------------
    cursor.execute("SELECT COUNT(*) FROM student_tasks")
    total_assignments = cursor.fetchone()[0]

    cursor.close()

    connection.close()
    #Load dashboard page 
    return render_template(
        "index.html",
        total_student=total_student,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments
    )

# Add Student page
@app.route("/add_student/", methods=["GET", "POST"])
def add_student():
    # check user login
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == "POST":
        First_name = request.form["First_name"]
        Last_name = request.form["Last_name"]
        Gender = request.form["Gender"]
        Mobile_number = request.form["Mobile_number"]
        Email = request.form["Email"]
        Course_name = request.form["Course_name"]

        connection = get_database_connection()

        cursor = connection.cursor()
        query = """
        INSERT INTO student 
        (
        First_name,
        Last_name,
        Gender,
        Mobile_number,
        Email,
        Course_name,
        Adimission_Date
        )
        VALUES (%s, %s, %s, %s, %s, %s, CURDATE())
        """
        cursor.execute(
            query, (First_name, Last_name, Gender, Mobile_number, Email, Course_name)
        )
        connection.commit()
        cursor.close()
        connection.close()
        return redirect("/student/")
    return render_template("add_student.html")


# Student page
@app.route("/student/")
def student():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM student"

    cursor.execute(query)

    student_list = cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template("student.html", student=student_list)


# Edit Student page
@app.route("/edit_student/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    # Create database connection
    connection = get_database_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Check form submission
    if request.method == "POST":

        First_name = request.form["First_name"]
        Last_name = request.form["Last_name"]
        Gender = request.form["Gender"]
        Mobile_number = request.form["Mobile_number"]
        Email = request.form["Email"]
        Course_name = request.form["Course_name"]

        # SQL Update Query
        query = """
            UPDATE student
            SET
                First_name = %s,
                Last_name = %s,
                Gender = %s,        
                Mobile_number = %s,
                Email = %s,
                Course_name = %s
                WHERE student_id = %s
            """

        # Execute query
        cursor.execute(
            query,
            (
                First_name,
                Last_name,
                Gender,
                Mobile_number,
                Email,
                Course_name,
                student_id
            )
        )

        # Save changes
        connection.commit()

        # Close connection
        cursor.close()

        connection.close()

        # Redirect to students list
        return redirect("/student")

    # Fetch existing student data
    query ="""
        SELECT * FROM student WHERE student_id = %s
        """

    # Execute query
    cursor.execute(query, (student_id,))

    # Fetch single student
    student = cursor.fetchone()

    # Close database connection
    cursor.close()
    connection.close()

    return render_template(
        "edit_student.html", 
        student=student
    )

# Delete Student 
@app.route("/delete_student/<int:student_id>")
def delete_student(student_id):
    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    #create cursor object
    cursor = connection.cursor()

    # SQL Delete Query
    query = "DELETE FROM student WHERE student_id = %s"

    # Execute query
    cursor.execute(query, (student_id,))

    # Save changes
    connection.commit()

    # Close database connection
    cursor.close()
    
    connection.close()

    # Redirect to students list
    return redirect("/student")

# Attendance page
@app.route("/attendance", methods=["GET", "POST"])
def attendance():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')
    # Create database connection
    connection = get_database_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Store attendance details in table
    if request.method == "POST":

        # Get form data
        student_id = request.form["student_id"]
        attendance_date = request.form["attendance_date"]
        attendance_status = request.form["attendance_status"]
        remarks = request.form["remarks"]

        # SQL Insert Query
        query = """
            INSERT INTO attendance (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES (%s, %s, %s, %s)
        """

        # Execute query
        cursor.execute(
            query,
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
        )

        # Save changes
        connection.commit()

        # Close database connection
        cursor.close()
        connection.close()

        # Redirect page
        return redirect("/attendance_report")

    # Fetch all student records
    query = """
        SELECT * FROM student
        ORDER BY First_name ASC
    """

    # Execute query
    cursor.execute(query)

    # Fetch all students
    student_list = cursor.fetchall()

    # Close database connection
    cursor.close()
    connection.close()

    # Load page
    return render_template(
        "attendance.html",
        students=student_list
    )



# Attendance report page
@app.route("/attendance_report")
def attendance_report():
    # check user login
    if 'user_id' not in session:
        return redirect('/login')

    # Create database connection
    connection = get_database_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL Query with INNER JOIN
    query = """
        SELECT
            student.student_id,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks,
            student.First_name,
            student.Last_name

        FROM attendance

        INNER JOIN student
            ON attendance.student_id = student.student_id

        ORDER BY attendance.attendance_id DESC
    """

    # Execute query
    cursor.execute(query)

    # Fetch all attendance records
    attendance_list = cursor.fetchall()

    # Close database connection
    cursor.close()
    connection.close()

    # Load page
    return render_template(
        "attendance_report.html",
        attendance_records=attendance_list
    )


# Add Tasks page
@app.route("/add_task", methods=["GET", "POST"])
def add_task():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')
    # Save tasks
    if request.method == "POST":

        # Get form data
        task_name = request.form["task_name"]
        task_description = request.form["task_description"]
        due_date = request.form["due_date"]
        maximum_marks = request.form["maximum_marks"]

        # Create database connection

        connection = get_database_connection()

        # Create cursor object

        cursor = connection.cursor()

        # SQL Insert Query

        query = """
            INSERT INTO tasks (
                task_name,
                task_description,
                due_date,
                maximum_marks
            )
            VALUES (%s, %s, %s, %s)
        """
        # Execute query
        cursor.execute(
            query, 
            (
                task_name, 
                task_description, 
                due_date, 
                maximum_marks
            )
        )

        # Save changes
    
        connection.commit()

        # Close  connection
        cursor.close()
        connection.close()
        # Redirect to tasks list page
        return redirect("/tasks")

    return render_template("add_task.html")

# Tasks page
@app.route("/tasks")
def tasks():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')
    
    # Create database connection
    connection = get_database_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL Query
    query ="""
    SELECT * FROM tasks ORDER BY task_id DESC
    """

    # Execute query
    cursor.execute(query)

    # Fetch all tasks
    task_list = cursor.fetchall()

    # Close database connection
    cursor.close()
    connection.close()

    # Load tasks list page 

    return render_template(
        "tasks.html",
        tasks=task_list
    )
#Assign task to the student
@app.route('/assign_task', methods=['GET','POST'])
def assign_task():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    #save assignment
    if request.method == 'POST':

        #get form data
        student_id =request.form['student_id']
        task_id =request.form['task_id']
        submission_status =request.form['submission_status']
        marks_obtained =request.form['marks_obtained']
        remarks = request.form['remarks']

        #SQL insert query
        query = """
            INSERT INTO student_tasks
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks,
                submission_date
            )
            VALUES
            (%s,%s,%s,%s,%s,CURDATE())
        """

        #cursor execute
        cursor.execute(
            query,
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks
            )
        )

        connection.commit()

        return redirect('/student_tasks')

    #fetch students
    cursor.execute("""
        SELECT * FROM student
        ORDER BY First_name ASC
    """)

    student_list = cursor.fetchall()

    #Fetch tasks
    cursor.execute("""
        SELECT * FROM tasks
        ORDER BY task_name ASC
    """)
    task_list= cursor.fetchall()

    #close connection
    cursor.close()

    connection.close()

    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )

#student task reports
@app.route('/student_tasks')
def student_tasks():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    #SQL query with multiple joins
    query ="""
        SELECT
            student_tasks.student_task_id,
            student_tasks.submission_status,
            student_tasks.marks_obtained,
            student_tasks.submission_date,
            student_tasks.remarks,

            student.First_name,
            student.Last_name,

            tasks.task_name,
            tasks.maximum_marks
        
            
        FROM student_tasks

        INNER JOIN student
          ON student_tasks.student_id = student.student_id

        INNER JOIN tasks
         ON student_tasks.task_id= tasks.task_id

        ORDER BY student_tasks.student_task_id DESC
    """
    cursor.execute(query)

    task_records =cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
        'student_tasks.html',
        task_records=task_records
    )
@app.route("/attendance_summary_records")
def attendance_summary():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')

    # Create database connection
    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    # SQL summary query
    query = """
    SELECT
        attendance_date,
        COUNT(attendance_id) AS total_records,
        SUM(
            CASE WHEN attendance_status = 'Present'
            THEN 1 ELSE 0 END
        ) AS total_present,
        SUM(
            CASE WHEN attendance_status = 'Absent'
            THEN 1 ELSE 0 END
        ) AS total_absent,
        SUM(
            CASE WHEN attendance_status = 'Leave'
            THEN 1 ELSE 0 END
        ) AS total_leave
    FROM attendance
    GROUP BY attendance_date
    ORDER BY attendance_date DESC
    """
    cursor.execute(query)
    attendance_summary_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
    "attendance_summary.html",
        attendance_summary_records=attendance_summary_records
    )
# student performance report
@app.route("/performance_report")
def performance_report():
    #check user login
    if 'user_id' not in session:
        return redirect('/login')
    # Create database connection
    connection = get_database_connection()
    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL query with group by and aggregate functions
    query = """
    SELECT
        student.student_id,
        student.First_name,
        student.Last_name,
        student.course_name,
        count(student_tasks.student_task_id) AS total_tasks,
        SUM(
            student_tasks.marks_obtained) as total_marks,
        avg(student_tasks.marks_obtained) as average_marks,
        SUM(case WHEN student_tasks.submission_status = 'Submitted'
            THEN 1 ELSE 0 END
        ) as submitted_tasks
    FROM student
    LEFT JOIN student_tasks ON student.student_id = student_tasks.student_id
    GROUP BY student.student_id, 
        student.First_name, 
        student.Last_name,  
        student.course_name
    ORDER BY total_marks DESC
    """
    cursor.execute(query)
    performance_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "performance_report.html",
        performance_records=performance_records
    )



if __name__ == "__main__":
   app.run(debug=True)