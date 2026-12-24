import os
import socket

import redis
from flask import Flask

app = Flask(__name__)

db = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", "6379")),
)


@app.route("/")
def hjem():
    return "Velkommen til CoderCo-telleren min!\n"


@app.route("/count")
def tell():
    antall = db.incr("besok")
    return f"Antall besøk: {antall} (container {socket.gethostname()})\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
