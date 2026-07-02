from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "9662a419aa5c701acb6281f7863eafad"

@app.route('/', methods=['GET', 'POST'])
def home():
    weather = None
    error = None

    if request.method == 'POST':
        city = request.form['city']

        if city == "":
            error = "Please enter a city name."
        else:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

            response = requests.get(url)
            data = response.json()

            if data.get("cod") != 200:
                error = "City not found."
            else:
                weather = {
                    "city": city,
                    "temperature_c": data["main"]["temp"],
                    "temperature_f": (data["main"]["temp"] * 9/5) + 32,
                    "humidity": data["main"]["humidity"],
                    "condition": data["weather"][0]["description"],
                    "wind": data["wind"]["speed"]
                }

    return render_template('index.html', weather=weather, error=error)

if __name__ == "__main__":
    app.run(debug=True, port=5001)

    