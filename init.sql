CREATE EXTENSION IF NOT EXISTS "vector";
CREATE TABLE items (
    id SERIAL PRIMARY KEY,
    content TEXT,
    embedding VECTOR(300)
);