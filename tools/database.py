import sqlite3

DB_PATH = 'database.db'

def get_connection():
    return sqlite3.connect(DB_PATH)

def rechercher_client(query: str) -> str:
    query = query.strip()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients WHERE id = ?", (query.upper(),))
    client = cursor.fetchone()
    if not client:
        cursor.execute("SELECT * FROM clients WHERE nom LIKE ?", (f"%{query}%",))
        client = cursor.fetchone()
    conn.close()
    if client:
        return f"Client : {client[1]} | Solde : {client[4]:.2f} € | Type de compte : {client[5]}"
    return f"Aucun client trouvé pour : '{query}'"

def rechercher_produit(query: str) -> str:
    query = query.strip()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produits WHERE id = ?", (query.upper(),))
    produit = cursor.fetchone()
    if not produit:
        cursor.execute("SELECT * FROM produits WHERE nom LIKE ?", (f"%{query}%",))
        produit = cursor.fetchone()
    conn.close()
    if produit:
        tva = produit[2] * 0.20
        prix_ttc = produit[2] + tva
        return (f"Produit : {produit[1]} | Prix HT : {produit[2]:.2f} € "
                f"| TVA : {tva:.2f} € | Prix TTC : {prix_ttc:.2f} € | Stock : {produit[3]}")
    return f"Aucun produit trouvé pour : '{query}'"

def lister_tous_les_clients(query: str = "") -> str:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients")
    clients = cursor.fetchall()
    conn.close()
    result = "Liste des clients :\n"
    for client in clients:
        result += f"  {client[0]} : {client[1]} | {client[5]} | Solde : {client[4]:.2f} €\n"
    return result

def lister_positions_portefeuille(query: str = "") -> str:
    """Retourne toutes les positions du portefeuille stockées en base de données."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT symbole, quantite, prix_achat, date_achat FROM positions ORDER BY symbole")
    positions = cursor.fetchall()
    conn.close()
    if not positions:
        return "Aucune position enregistrée dans le portefeuille."
    result = "Positions du portefeuille (données base de données) :\n"
    for pos in positions:
        symbole, quantite, prix_achat, date_achat = pos
        valeur_achat = quantite * prix_achat
        result += (f"  {symbole} : {quantite} actions | "
                   f"Prix d'achat : {prix_achat:.2f} $/action | "
                   f"Valeur d'achat : {valeur_achat:.2f} $ | "
                   f"Acheté le : {date_achat}\n")
    return result