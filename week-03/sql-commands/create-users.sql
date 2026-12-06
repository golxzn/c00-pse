CREATE TABLE IF NOT EXISTS Users (
  id       INT PRIMARY KEY,
  name    TEXT NOT NULL,
  email   TEXT NOT NULL UNIQUE
  phone   TEXT,
)
