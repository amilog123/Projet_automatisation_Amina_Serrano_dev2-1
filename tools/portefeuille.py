import yfinance as yf

def calculer_portefeuille(input_str: str) -> str:
    """
    Calcule la valeur totale d'un portefeuille d'actions.
    Entrée : "SYMBOLE:QUANTITE|SYMBOLE:QUANTITE"
    Exemple : "AAPL:10|MSFT:5|TSLA:3"
    """
    try:
        lignes = input_str.strip().split('|')
        total = 0.0
        total_hier = 0.0
        result = "📊 Analyse du portefeuille :\n"
        result += "-" * 40 + "\n"

        for ligne in lignes:
            symbole, quantite = ligne.strip().split(':')
            symbole = symbole.strip().upper()
            quantite = int(quantite.strip())

            ticker = yf.Ticker(symbole)
            hist = ticker.history(period="2d")

            if hist.empty:
                result += f"  {symbole} : données indisponibles\n"
                continue

            cours = hist['Close'].iloc[-1]
            cours_hier = hist['Close'].iloc[-2]
            valeur = cours * quantite
            valeur_hier = cours_hier * quantite
            variation = ((cours - cours_hier) / cours_hier) * 100
            tendance = '📈' if variation >= 0 else '📉'

            result += (f"  {symbole} {tendance} : {quantite} actions × "
                      f"{cours:.2f}$ = {valeur:.2f}$ ({variation:+.2f}%)\n")

            total += valeur
            total_hier += valeur_hier

        variation_totale = ((total - total_hier) / total_hier) * 100
        tendance_totale = '📈' if variation_totale >= 0 else '📉'
        result += "-" * 40 + "\n"
        result += f"💰 Valeur totale : {total:.2f}$\n"
        result += f"📊 Variation globale : {variation_totale:+.2f}% {tendance_totale}"
        return result

    except Exception as e:
        return f"Erreur : {str(e)}"