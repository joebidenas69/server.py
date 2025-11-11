from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/activate", methods=["POST"])
def activate():
    data = request.json
    key = data.get("key")
    hwid = data.get("hwid")
    # simple activation logic here
    return jsonify({"success": True, "message": "Activated!"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))  # Render sets PORT automatically
    app.run(host="0.0.0.0", port=port)
