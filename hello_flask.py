from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)

@app.route('/')
def hello():
    a1 =  '<p> <h1> Hello, World from Flask!</h1> </p>'
    a2 = '<p> Adrion Paolo Garcia. :agarcia </p>'
    a3 = '<p> Haruka Saito. :hsaito </p>'


    return a1 + a2 + a3

@app.route('/welcome')
def wc():
    s1 = 'Welcome to my page!'
    s2 = 'Have a nice day!'
    return s1 + s2

@app.route('/justin')
def t_test():
    return render_template('my_template_1.html')