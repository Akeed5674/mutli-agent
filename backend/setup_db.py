import sqlite3

def setup_database():
    conn = sqlite3.connect('crm_triage.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            is_vip BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER,
            message TEXT NOT NULL,
            sentiment TEXT,
            assigned_queue TEXT,
            status TEXT DEFAULT 'open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(id) ON DELETE CASCADE
        )
    ''')

    cursor.execute('''
        INSERT OR IGNORE INTO clients (name, email, is_vip) VALUES 
        ('Alex Vance', 'alex.vance@corporate.com', 1),
        ('Sarah Jenkins', 's.jenkins@retail.com', 0)
    ''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    setup_database()