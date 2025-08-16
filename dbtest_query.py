import sqlite3

conn = sqlite3.connect("chatbot.db")
cursor = conn.cursor()
cursor.execute("""
    SELECT users.alias, emotions.label, interactions.message, interactions.bot_response, interactions.timestamp
    FROM interactions
    JOIN users ON interactions.user_id = users.id
    JOIN emotions ON interactions.emotion_id = emotions.id
    ORDER BY interactions.timestamp DESC
    LIMIT 5
""")
for row in cursor.fetchall():
    print(row)
conn.close()