from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")

    # INTENTIONALLY VULNERABLE
    result = os.popen("ping -c 1 " + host).read()

    return f"<pre>{result}</pre>"

app.run(host="127.0.0.1", port=5000)
