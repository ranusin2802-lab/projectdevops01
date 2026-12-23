
import os
import random
import time

import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

# Database configuration from environment variables
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "quotesdb")
DB_USER = os.getenv("DB_USER", "quotesuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "quotespass")

# Connect to PostgreSQL
def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

# Create database table and insert initial quotes
def initialize_database():
    for attempt in range(10):
        try:
            conn = get_db_connection()
            cur = conn.cursor()

            cur.execute("""
                CREATE TABLE IF NOT EXISTS quotes (
                    id SERIAL PRIMARY KEY,
                    quote TEXT NOT NULL,
                    author VARCHAR(255) NOT NULL
                )
            """)

            cur.execute("""
                INSERT INTO quotes (quote, author)
                SELECT %s, %s
                WHERE NOT EXISTS (
                    SELECT 1 FROM quotes WHERE quote = %s
                )
            """, (
                "Simplicity is the soul of efficiency.",
                "Austin Freeman",
                "Simplicity is the soul of efficiency."
            ))

            cur.execute("""
                INSERT INTO quotes (quote, author)
                SELECT %s, %s
                WHERE NOT EXISTS (
                    SELECT 1 FROM quotes WHERE quote = %s
                )
            """, (
                "First, solve the problem. Then, write the code.",
                "John Johnson",
                "First, solve the problem. Then, write the code."
            ))

            cur.execute("""
                INSERT INTO quotes (quote, author)
                SELECT %s, %s
                WHERE NOT EXISTS (
                    SELECT 1 FROM quotes WHERE quote = %s
                )
            """, (
                "Make it work, make it right, make it fast.",
                "Kent Beck",
                "Make it work, make it right, make it fast."
            ))

            conn.commit()
            cur.close()
            conn.close()

            print("Database initialized successfully!")
            return

        except psycopg2.OperationalError as error:
            print(f"Database not ready. Attempt {attempt + 1}/10: {error}")
            time.sleep(3)

    raise RuntimeError("Could not connect to PostgreSQL after 10 attempts.")

# Health check
@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({"status": "ok", "database": "connected"})
    except psycopg2.Error:
        return jsonify({"status": "error", "database": "disconnected"}), 503

# Get a random quote
@app.route("/quote", methods=["GET"])
def quote():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT quote, author FROM quotes ORDER BY RANDOM() LIMIT 1")
    result = cur.fetchone()

    cur.close()
    conn.close()

    if result is None:
        return jsonify({"message": "No quotes available"}), 404

    return jsonify({"quote": result[0], "author": result[1]})

# Get all quotes
@app.route("/quotes", methods=["GET"])
def get_quotes():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, quote, author FROM quotes ORDER BY id")
    results = cur.fetchall()

    cur.close()
    conn.close()

    quotes = [
        {"id": row[0], "quote": row[1], "author": row[2]}
        for row in results
    ]

    return jsonify(quotes)

# Add a new quote
@app.route("/quotes", methods=["POST"])
def add_quote():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be JSON"}), 400

    quote_text = data.get("quote")
    author = data.get("author")

    if not isinstance(quote_text, str) or not quote_text.strip():
        return jsonify({"error": "Quote is required"}), 400

    if not isinstance(author, str) or not author.strip():
        return jsonify({"error": "Author is required"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO quotes (quote, author) VALUES (%s, %s) RETURNING id",
        (quote_text.strip(), author.strip())
    )

    quote_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({
        "message": "Quote added successfully!",
        "id": quote_id,
        "quote": quote_text.strip(),
        "author": author.strip()
    }), 201

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)

