import sqlite3
from pathlib import Path


def connect():
    db = sqlite3.connect(':memory:')
    db.execute('PRAGMA foreign_keys = ON')
    db.executescript(Path(__file__).with_name('schema.sql').read_text('utf8'))
    return db


def record(db, ticket, status):
    db.execute('INSERT INTO history(ticket_id,status_id) VALUES(?,?)',
               (ticket, status))


def insert(db, title, employee, category, priority):
    with db:
        ticket = db.execute(
            'INSERT INTO tickets VALUES(NULL,?,?,?,?,1)',
            (title, employee, category, priority)).lastrowid
        record(db, ticket, 1)
        return ticket


def current(db, ticket):
    row = db.execute('SELECT status_id FROM tickets WHERE id=?', (ticket,)).fetchone()
    if not row:
        raise LookupError(ticket)
    return row[0]


def update(db, ticket, status):
    with db:
        db.execute('UPDATE tickets SET status_id=? WHERE id=?', (status, ticket))
        record(db, ticket, status)


def timeline(db, ticket):
    return [r[0] for r in db.execute(
        'SELECT s.name FROM history h JOIN statuses s ON s.id=h.status_id '
        'WHERE h.ticket_id=? ORDER BY h.id', (ticket,))]
