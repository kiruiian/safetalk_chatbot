import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()

    # Users table with alias only
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alias TEXT UNIQUE
        )
    ''')

    # Emotions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS emotions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            label TEXT UNIQUE
        )
    ''')

    # Interactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            user_id INTEGER,
            message TEXT,
            emotion_id INTEGER,
            bot_response TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (emotion_id) REFERENCES emotions(id)
        )
    ''')

    # Feedback table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            interaction_id INTEGER,
            rating TEXT,
            comments TEXT,
            FOREIGN KEY (interaction_id) REFERENCES interactions(id)
        )
    ''')

    conn.commit()
    conn.close()

def get_or_create_user(alias):
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM users WHERE alias = ?', (alias,))
    user = cursor.fetchone()
    if user:
        user_id = user[0]
    else:
        cursor.execute('INSERT INTO users (alias) VALUES (?)', (alias,))
        user_id = cursor.lastrowid
        conn.commit()
    conn.close()
    return user_id

def get_or_create_emotion(label):
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM emotions WHERE label = ?', (label,))
    emotion = cursor.fetchone()
    if emotion:
        emotion_id = emotion[0]
    else:
        cursor.execute('INSERT INTO emotions (label) VALUES (?)', (label,))
        emotion_id = cursor.lastrowid
        conn.commit()
    conn.close()
    return emotion_id

def log_interaction(user_id, message, emotion_id, bot_response):
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO interactions (timestamp, user_id, message, emotion_id, bot_response)
        VALUES (?, ?, ?, ?, ?)
    ''', (datetime.now().isoformat(), user_id, message, emotion_id, bot_response))
    conn.commit()
    conn.close()

def log_feedback(interaction_id, rating, comments=None):
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO feedback (interaction_id, rating, comments)
        VALUES (?, ?, ?)
    ''', (interaction_id, rating, comments))
    conn.commit()
    conn.close()