from flask import Flask, render_template, request

app = Flask(__name__)

def convert_temp(celsius):
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return round(fahrenheit, 2), round(kelvin, 2)

@app.route("/", methods=["GET", "POST"])
def home():
    fahrenheit = kelvin = None
    error = None

    if request.method == "POST":
        try:
            celsius = float(request.form["celsius"])
            fahrenheit, kelvin = convert_temp(celsius)
        except ValueError:
            error = "Please enter a valid number."

    return render_template("index.html", fahrenheit=fahrenheit, kelvin=kelvin, error=error)

if __name__ == "__main__":
    app.run(debug=True)
