from flask import Flask, render_template
from data import db_session

app = Flask(__name__)
db_session.global_init("db/flowersShop.db")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/basket')
def basket():
    return render_template('basket.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)

