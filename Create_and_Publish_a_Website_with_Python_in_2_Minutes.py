from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome To My 1st Website!"

app.run(host='0.0.0.0')