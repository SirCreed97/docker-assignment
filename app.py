from flask import Flask, request
import os
import redis

app = Flask(__name__)

DATA_FILE = "/app/data/history.txt"
os.makedirs("/app/data", exist_ok=True)

try:
    r = redis.Redis(host="redis", port=6379, decode_responses=True)
    r.ping()
except:
    r = None

def love_score(name1, name2):
    combined = (name1 + name2).lower().replace(" ", "")
    return sum(ord(c) for c in combined) % 101

@app.route("/")
def home():
    return """
    <h1>Love Calculator</h1>
    <form action="/calculate">
        <input name="name1" placeholder="Your name" required>
        <input name="name2" placeholder="Partner name" required>
        <button type="submit">Calculate</button>
    </form>
    <br>
    <a href="/history">View History</a>
    """

@app.route("/calculate")
def calculate():
    name1 = request.args.get("name1", "")
    name2 = request.args.get("name2", "")
    score = love_score(name1, name2)
    result = f"{name1} + {name2} = {score}%\n"

    with open(DATA_FILE, "a") as f:
        f.write(result)

    count = r.incr("total_calculations") if r else "N/A"

    return f"""
    <h2>{name1} + {name2} = {score}%</h2>
    <p>Total calculations: {count}</p>
    <a href="/">Calculate again</a> | <a href="/history">View History</a>
    """

@app.route("/history")
def history():
    if not os.path.exists(DATA_FILE):
        return "No history yet. <a href='/'>Go back</a>"
    with open(DATA_FILE) as f:
        data = f.read()
    return f"<h2>History</h2><pre>{data}</pre><a href='/'>Go back</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)