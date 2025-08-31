from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

# Path to backend data file
DATA_FILE = "data.json"

@app.route('/api', methods=['GET'])
def get_data():
    try:
        if not os.path.exists(DATA_FILE):
            return jsonify({"error": "Data file not found"}), 404

        with open(DATA_FILE, "r") as f:
            data = json.load(f)

        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
