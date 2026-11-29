import os
from flask import Flask, render_template

BASE = os.path.dirname(os.path.abspath(__file__))
print("Looking for templates in:", os.path.join(BASE, "templates"))

app = Flask(__name__,
            template_folder=os.path.join(BASE, "templates"),
            static_folder=os.path.join(BASE, "static"))

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":

    app.run(debug=True)


 