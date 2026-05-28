from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/solar')
def solar_data():
    url = 'https://services.swpc.noaa.gov/products/summary/solar-wind-speed.json'

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        # ultimele date reale
        latest = data[-1]

        return jsonify({
            "wind_speed": latest[1]
        })

    except Exception as e:
        return jsonify({
            "error": str(e),
            "source": "solar"
        }), 500


@app.route('/api/geostorm')
def geostorm_data():

    url = 'https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json'

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        latest = data[-1]

        return jsonify({
            "kp_index": latest[1]
        })

    except Exception as e:
        return jsonify({
            "error": str(e),
            "source": "geostorm"
        }), 500


@app.route('/api/alerts')
def alerts():
    url = 'https://services.swpc.noaa.gov/products/alerts.json'

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        latest_alerts = data[:5]

        return jsonify(latest_alerts)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)