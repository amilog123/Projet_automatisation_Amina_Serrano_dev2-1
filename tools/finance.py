import yfinance as yf

# Noms connus pour l'affichage (non exhaustif — tout symbole yfinance valide est accepté)
NOMS_CONNUS = {
    "AAPL": "Apple Inc.",
    "MSFT": "Microsoft Corp.",
    "GOOGL": "Alphabet (Google)",
    "LVMH": "LVMH Moët Hennessy",
    "TSLA": "Tesla Inc.",
    "AIR": "Airbus SE",
    "AMZN": "Amazon.com Inc.",
    "NFLX": "Netflix Inc.",
    "NVDA": "NVIDIA Corp.",
    "META": "Meta Platforms Inc.",
}

CRYPTOS = {
    "BTC": "BTC-USD",
    "ETH": "ETH-USD",
    "SOL": "SOL-USD",
    "BNB": "BNB-USD",
    "DOGE": "DOGE-USD",
}

def obtenir_cours_action(symbole: str) -> str:
    symbole = symbole.strip().upper()
    nom = NOMS_CONNUS.get(symbole, symbole)
    try:
        ticker = yf.Ticker(symbole)
        hist = ticker.history(period="2d")
        if hist.empty:
            return f"Symbole '{symbole}' invalide ou données indisponibles. Vérifiez le symbole boursier."
        cours = hist['Close'].iloc[-1]
        cours_hier = hist['Close'].iloc[-2] if len(hist) >= 2 else cours
        variation = ((cours - cours_hier) / cours_hier) * 100
        volume = hist['Volume'].iloc[-1]
        tendance = '📈' if variation >= 0 else '📉'
        return (f"{symbole} ({nom}) {tendance}\n"
                f"Cours : {cours:.2f} $ | Variation : {variation:+.2f}% | Volume : {volume:,.0f}")
    except Exception as e:
        return f"Erreur pour '{symbole}' : {str(e)}"

def obtenir_cours_crypto(symbole: str) -> str:
    symbole = symbole.strip().upper()
    if symbole not in CRYPTOS:
        return f"Crypto '{symbole}' non supportée. Symboles disponibles : {', '.join(CRYPTOS.keys())}."
    try:
        ticker = yf.Ticker(CRYPTOS[symbole])
        hist = ticker.history(period="2d")
        if hist.empty:
            return f"Données indisponibles pour {symbole}."
        cours = hist['Close'].iloc[-1]
        cours_hier = hist['Close'].iloc[-2] if len(hist) >= 2 else cours
        variation = ((cours - cours_hier) / cours_hier) * 100
        tendance = '📈' if variation >= 0 else '📉'
        return (f"{symbole} {tendance}\n"
                f"Cours : {cours:.2f} $ | Variation : {variation:+.2f}%")
    except Exception as e:
        return f"Erreur pour {symbole} : {str(e)}"