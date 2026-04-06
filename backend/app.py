from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def get_db_connection():
    conn = sqlite3.connect('crm_triage.db')
    conn.row_factory = sqlite3.Row
    return conn

def analyze_sentiment(text):
    negative_triggers = ['angry', 'terrible', 'worst', 'broken', 'unacceptable', 'fail', 'ruined', 'issue', 'bad']
    words = text.lower().split()
    if any(word in words for word in negative_triggers):
        return "negative"
    return "positive"

def get_client_data(email):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, is_vip, name FROM clients WHERE email = ?", (email,))
    result = cursor.fetchone()
    conn.close()
    return dict(result) if result else None

def route_ticket(sentiment, is_vip):
    if sentiment == "negative" and is_vip:
        return "CRITICAL_ESCALATION"
    elif sentiment == "negative":
        return "HIGH_PRIORITY"
    return "STANDARD_QUEUE"

@app.route('/api/tickets', methods=['POST'])
def process_ticket():
    data = request.json
    if not data or 'email' not in data or 'message' not in data:
        return jsonify({"error": "Invalid payload"}), 400

    client_data = get_client_data(data['email'])
    
    is_vip = client_data['is_vip'] if client_data else False
    client_id = client_data['id'] if client_data else None

    sentiment = analyze_sentiment(data['message'])
    routing_queue = route_ticket(sentiment, is_vip)

    if client_id:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tickets (client_id, message, sentiment, assigned_queue) VALUES (?, ?, ?, ?)",
            (client_id, data['message'], sentiment, routing_queue)
        )
        conn.commit()
        conn.close()

    return jsonify({
        "status": "processed",
        "queue": routing_queue,
        "sentiment": sentiment,
        "is_vip": is_vip
    }), 200

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT t.id, t.message, t.sentiment, t.assigned_queue, t.status, t.created_at, c.name, c.email, c.is_vip
        FROM tickets t
        JOIN clients c ON t.client_id = c.id
        ORDER BY 
            CASE WHEN t.assigned_queue = 'CRITICAL_ESCALATION' THEN 1
                 WHEN t.assigned_queue = 'HIGH_PRIORITY' THEN 2
                 ELSE 3 END,
            t.created_at DESC
    """)
    tickets = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(tickets), 200

if __name__ == '__main__':
    app.run(port=5000)