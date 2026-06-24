import sqlite3

conn = sqlite3.connect('support.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS tickets(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue TEXT NOT NULL,
    priority TEXT,
    status TEXT
)
''')

conn.commit()

def create_ticket(issue, priority):
    cursor.execute(
        "INSERT INTO tickets(issue,priority,status) VALUES(?,?,?)",
        (issue, priority, "Open")
    )
    conn.commit()

def view_tickets():
    cursor.execute("SELECT * FROM tickets")
    return cursor.fetchall()

def update_status(ticket_id, status):
    cursor.execute(
        "UPDATE tickets SET status=? WHERE id=?",
        (status, ticket_id)
    )
    conn.commit()

def delete_ticket(ticket_id):
    cursor.execute(
        "DELETE FROM tickets WHERE id=?",
        (ticket_id,)
    )
    conn.commit()

def search_ticket(keyword):
    cursor.execute(
        "SELECT * FROM tickets WHERE issue LIKE ?",
        ('%' + keyword + '%',)
    )
    return cursor.fetchall()

