from flask import Flask, flash, render_template, request

from weather import get_7day_forecast

app = Flask(__name__)
app.secret_key = "FLASK_SECRET_KEY"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        location = request.form.get("location")
        if not location:
            flash("Please enter a city or country")
            return render_template("index.html")

        try:
            data = get_7day_forecast(location)
            return render_template("forecast.html", data=data)
        except Exception as err:
            flash(f"Error: {err}")
            return render_template("index.html")

    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
