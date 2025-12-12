from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Mock data
    staff = ["Alice Johnson", "Bob Smith", "Charlie Brown"]
    return render_template('index.html', staff=staff)

@app.route('/add')
def add_staff():
    return render_template('add_staff.html')

@app.route('/help')
def help_page():
    return render_template('help.html')

if __name__ == '__main__':
    app.run(debug=True)