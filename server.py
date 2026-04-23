from flask import Flask, request, jsonify
import time

app = Flask(__name__)

# 👉 Yaha tum expiry control karoge
licenses = {
    "ABC123": 1776882599  # 30 April 2026
}

@app.route("/check")
def check():
    key = request.args.get("key")

    if key not in licenses:
        return jsonify({"status": "invalid"})

    if time.time() > licenses[key]:
        return jsonify({"status": "expired"})

    return jsonify({"status": "valid"})

# ⚠️ IMPORTANT: Render ke liye ye line better hai
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
