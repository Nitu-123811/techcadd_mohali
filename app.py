

from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/greet")
def home1():
    return "hii how are you"

@app.route("/about")
def about():
    return "how about you"



if __name__ == "__main__":
    app.run(debug=True)

