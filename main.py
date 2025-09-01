import requests

url = "https://api.coingecko.com/api/v3/simple/price"
moedas = ["bitcoin", "ethereum", "dogecoin", "solana", "litecoin"]
params = {"ids": ",".join(moedas), "vs_currencies": "usd"}

response = requests.get(url, params=params)
data = response.json()

for moeda in moedas:
    print(moeda.capitalize(), ":", data[moeda]["usd"], "USD")
