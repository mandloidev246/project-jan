from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def check_db():
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            port=int(os.getenv("DB_PORT"))
        )
        conn.close()
        return True
    except Exception:
        return False

@app.route("/")
def home():
    return "App is running"

@app.route("/health")
def health():
    if check_db():
        return "OK", 200
    return "DB Unhealthy", 500

if __name__ == "__main__":
    app.run()
