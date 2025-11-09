from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    with open('index.html', 'r') as f:
        return f.read()

@app.route('/styles.css')
def css():
    with open('styles.css', 'r') as f:
        return f.read(), 200, {'Content-Type': 'text/css'}

if __name__ == '__main__':
    app.run(debug=True)