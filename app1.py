from flask import Flask, redirect

app = Flask(__name__)

@app.route('/')
def Home():
    return "Welcome to Home Page"


@app.route('/admin')
def Admin():
    return "Welcome to Admin Page"


@app.route('/user/<username>')   # http://127.0.0.1:5000/user/hari
def User(username):
    if username == 'admin':
        return redirect('/admin')

    return f"username is : {username}"


app.run(debug=True)