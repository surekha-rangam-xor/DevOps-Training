from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)


def get_db_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        port=5432
    )


@app.route("/")
def home():
    return "Welcome to Three-Tier Application!"



@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/db-test")
def db_test():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT version();")
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return jsonify({
            "database": "connected",
            "version": result[0]
        })
 
    except Exception as error:
        return jsonify({
            "database": "connection failed",
            "error": str(error)
        }), 500
 
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
 
