import requests
from flask import Flask, jsonify, render_template, make_response

app = Flask(__name__)

CACHE_DURATION = 10  # client-side cache duration in seconds

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/weather")
def get_weather():
    # Fetch fresh data from Open-Meteo
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 51.5074,
        "longitude": -0.1278,
        "current_weather": True,
        "timezone": "Europe/London"
    }
    response = requests.get(url, params=params)
    api_data = response.json()

    data = {
        "city": "London",
        "temperature": api_data["current_weather"]["temperature"],
        "condition": api_data["current_weather"]["weathercode"],
        "source": "server (fresh)"
    }

    # Create response with Cache-Control header
    response = make_response(jsonify(data))
    response.headers["Cache-Control"] = f"public, max-age={CACHE_DURATION}"
    return response

if __name__ == "__main__":
    app.run(debug=True)
