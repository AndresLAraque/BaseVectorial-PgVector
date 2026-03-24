from fastapi import FastAPI
import psycopg2
import numpy as np
import time

app = FastAPI()

for i  in range(5):
    try:
        conn = psycopg2.connect(
            host="db",
            database="vector_db",
            user="user",
            password="password"
        )
    except Exception as e:
        print(f"Error connecting to database: {e}")
        time.sleep(2)
        continue

def fake_embedding(text):
    # Simulacion de un embedding de texto a vector (Conectar acá OpenIA)
    return np.random.rand(300).tolist()

@app.post("/insert")
def insert_item(content: str):
    emb = fake_embedding(content)
    cur = conn.cursor()
    cur.execute("INSERT INTO items (content, embedding) VALUES (%s, %s)", (content, emb)) # Entender
    conn.commit()
    cur.close()
    return {"message": "Inserted", "embedding": emb}

@app.get("/search")
def search():
    query_embedding = np.random.rand(300).tolist()
    cur = conn.cursor()
    try:
        cur.execute(
            """
            SELECT content, embedding <-> %s::vector AS distance
            FROM items
            ORDER BY distance
            LIMIT 5;
            """,
            (query_embedding,)
        )

        results = cur.fetchall()
        return {"results": results}

    except Exception as e:
        conn.rollback()
        return {"error": str(e)}

    finally:
        cur.close()