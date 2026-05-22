import sqlite3 as sql

DATABASE = "clientes.db"

def initDB():
    conn = sql.connect(DATABASE)
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY, nome TEXT, sobrenome TEXT, email TEXT, cpf TEXT)")
    conn.commit()
    conn.close()

def view():
    conn = sql.connect(DATABASE)
    cur = conn.cursor()
    cur.execute("SELECT * FROM clientes")
    rows = cur.fetchall()
    conn.close()
    return rows

def search(nome="", sobrenome="", email="", cpf=""):
    conn = sql.connect(DATABASE)
    cur = conn.cursor()
    cur.execute("SELECT * FROM clientes WHERE nome=? OR sobrenome=? OR email=? OR cpf=?", (nome, sobrenome, email, cpf))
    rows = cur.fetchall()
    conn.close()
    return rows

def insert(nome, sobrenome, email, cpf):
    conn = sql.connect(DATABASE)
    cur = conn.cursor()
    cur.execute("INSERT INTO clientes VALUES(NULL,?,?,?,?)", (nome, sobrenome, email, cpf))
    conn.commit()
    conn.close()

def update(id, nome, sobrenome, email, cpf):
    conn = sql.connect(DATABASE)
    cur = conn.cursor()
    cur.execute("UPDATE clientes SET nome=?, sobrenome=?, email=?, cpf=? WHERE id=?", (nome, sobrenome, email, cpf, id))
    conn.commit()
    conn.close()

def delete(id):
    conn = sql.connect(DATABASE)
    cur = conn.cursor()
    cur.execute("DELETE FROM clientes WHERE id=?", (id,))
    conn.commit()
    conn.close()
