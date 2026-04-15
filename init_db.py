import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS clients (
        id TEXT PRIMARY KEY,
        nom TEXT,
        email TEXT,
        ville TEXT,
        solde_compte REAL,
        type_compte TEXT,
        date_inscription TEXT,
        achats_total REAL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS produits (
        id TEXT PRIMARY KEY,
        nom TEXT,
        prix_ht REAL,
        stock INTEGER
    )
''')

# Table des positions du portefeuille d'investissement (D1)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS positions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        symbole TEXT NOT NULL,
        quantite INTEGER NOT NULL,
        prix_achat REAL NOT NULL,
        date_achat TEXT NOT NULL
    )
''')

clients = [
    ('C001', 'Marie Dupont', 'marie.dupont@email.fr', 'Paris', 15420.50, 'Premium', '2021-03-15', 8750.00),
    ('C002', 'Jean Martin', '', '', 3200.00, 'Standard', '', 0),
    ('C003', 'Sophie Bernard', '', '', 28900.00, 'VIP', '', 0),
    ('C004', 'Lucas Petit', '', '', 750.00, 'Standard', '', 0),
]

produits = [
    ('P001', 'Ordinateur portable Pro', 899.00, 45),
    ('P002', 'Souris ergonomique', 49.90, 120),
    ('P003', 'Bureau réglable', 350.00, 18),
    ('P004', 'Casque audio sans fil', 129.00, 67),
    ('P005', 'Écran 27 pouces 4K', 549.00, 30),
]

positions = [
    ('AAPL',  10, 150.00, '2023-01-15'),
    ('MSFT',   5, 280.00, '2023-03-10'),
    ('TSLA',   3, 200.00, '2023-06-01'),
    ('GOOGL',  2, 2500.00, '2022-11-20'),
    ('NVDA',   8, 400.00, '2024-01-08'),
]

cursor.executemany('INSERT OR IGNORE INTO clients VALUES (?,?,?,?,?,?,?,?)', clients)
cursor.executemany('INSERT OR IGNORE INTO produits VALUES (?,?,?,?)', produits)
cursor.executemany(
    'INSERT INTO positions (symbole, quantite, prix_achat, date_achat) '
    'SELECT ?,?,?,? WHERE NOT EXISTS (SELECT 1 FROM positions WHERE symbole=?)',
    [(s, q, p, d, s) for s, q, p, d in positions]
)

conn.commit()
conn.close()
print("Base de données créée avec succès !")