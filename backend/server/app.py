from flask import Flask, jsonify, request
import closest_stops as c

app = Flask(__name__)

@app.route("/stops/nearby")
def curr_location():
    lat = (request.args.get('lat'))
    lon = (request.args.get('lon'))

    if lat == None or lon == None:
        return jsonify({"error": "lat or lon is bad...try again maybe?"}), 400

    try:
        lat = float(lat)
        lon = float(lon)

    except ValueError:
        return jsonify({"error": "lat or lon is bad...try again maybe?"}), 400

    l = c.closest_stops(lat=lat, lon=lon)

    return jsonify(l), 200

if __name__ == "__main__":
    app.run(port=5001, debug=False)
