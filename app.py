""""
FLASK APPLICATION MAIN FILE
This file controls routing,sessions,cookies,
file upload and template rendering
"""
# IMPORTS
from flask import Flask,render_template,request,redirect,url_for,flash,make_response,session
from werkzeug.utils import secure_filename
import os

# APPLICATION SETUP
app=Flask(__name__)
app.secret_key="secret123"
app.config['UPLOAD_FOLDER']='uploads'

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD FOLDER'])

# HOME PAGE ROUTE
@app.route('/')
def home():
    """
    Home page route
    Renders the home.html template
    """
    return render_template('home.html')

# VARIABLE ROUTE
@app.route('/hello/<name>')
def hello(name):
    """
    Variable route example
    captures <name> from URL and displays a personalized message
    """
    return f"Hello {name}, welcome to Flask!"

# LOGIN ROUTE
@app.route('/login',methods=['GET','POST'])
def login():
    """
    Login route to handle GET and POST resquests
    GET: Display the login page
    POST: Process login form and store username in session
    """
    if request.method == 'POST':
        username=request.form['username']
        session['user']=username
        flash('Login successful!')
        return redirect(url_for('dashboard'))
    return render_template('login.html')

# Dashboard Route
@app.route('/dashboard')
def dashboard():
    user=session.get('user')
    return render_template('dashboard.html',user=user)  

# LOGOUT ROUTE
@app.route('/logout')
def logout():
    session.pop('user',None)
    flash("Logged out successfully")
    return redirect(url_for('home'))

# SET COOKIE ROUTE
@app.route('/set-cookie')
def set_cookie():
    # Create response object
    response=make_response("Cookie has been set")
    # Store cookie in user's browser
    response.set_cookie('course','Flask')
    return response

# GET COOKIE ROUTE
@app.route('/get-cookie')
def get_cookie():
    # Get cookie value from request
    course=request.cookies.get('course')
    return f"Cookie value is: {course}"

# FILE UPLOAD ROUTE
@app.route("/upload",methods=["GET","POST"])
def upload():
    if request.method=='POST':
        file=request.files.get("file")
        if not file or file.filename=="":
            flash("No file selected","error")
            return redirect(url_for("upload"))
        filename=secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"],filename))
        flash("File uploaded successfully!","success")
        return redirect(url_for("upload"))
    return render_template("upload.html")

# ERROE HANDLER
@app.errorhandler(404)
def page_not_found(e):
    """
    custom 404 error page
    """
    return render_template('404.html'),404

# RUN SERVER
if __name__=='__main__':
    app.run(debug=True)