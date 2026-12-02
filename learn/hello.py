# flask --app hello run
# flask --app hello run --debug

from flask import Flask, url_for, request, render_template

app = Flask(__name__)

# can declare diff methods here and use if else or can use @app.get / @app.post instead
@app.route("/", methods=['GET'])
def hello_world():
    return "<p>Hello, World!</p>"

@app.route('/hi/')
@app.route('/hi/<name>')
def hello(name=None):
    return render_template('hi.html', person=name)

@app.route('/projects/')
def projects():
    return 'The project page'

@app.route('/about')
def about():
    return 'The about page'

# converter for datatype - int, string, float, path, uuid
@app.route('/user/<int:user_id>')
def profile(user_id):
    return f'User {user_id}'

with app.test_request_context(): # use this for testing the url outside any function
    print(url_for('about'))  # function name


# url_for - backtracking the url from the function name - no need to remeber the hard code urls in code

