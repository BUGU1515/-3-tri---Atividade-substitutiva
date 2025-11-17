from flask import Flask, render_template, redirect, request

app = Flask(__name__)


SITE_NAME = "Google Copy Flask"


@app.route("/")
def index():
    return render_template("index.html", site_name=SITE_NAME)


@app.route("/images")
def images():
    return render_template("images.html", site_name=SITE_NAME)


@app.route("/advanced")
def advanced():
    return render_template("advanced.html", site_name=SITE_NAME)


@app.route("/go")
def go():
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
