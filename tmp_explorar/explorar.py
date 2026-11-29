import json, os, urllib.parse, urllib.request
K = os.environ["SERPAPI_KEY"]
def q(**p):
    base = dict(engine="google_flights", adults=6, currency="BRL", hl="pt-BR", gl="br", api_key=K)
    base.update(p)
    with urllib.request.urlopen("https://serpapi.com/search.json?" + urllib.parse.urlencode(base), timeout=90) as r:
        return json.load(r)
def show(rotulo, **p):
    d = q(**p)
    print(f"\n===== {rotulo} | {p}")
    if "error" in d: print("ERRO", d["error"]); return
    ops = d.get("best_flights", []) + d.get("other_flights", [])
    ops = sorted([o for o in ops if "price" in o], key=lambda o: o["price"])
    for o in ops[:12]:
        t = o["flights"]
        print(f"R$ {o['price']/6:>7.0f}/pp | {t[0]['departure_airport']['time']} {t[0]['departure_airport']['id']} -> "
              f"{t[-1]['arrival_airport']['id']} {t[-1]['arrival_airport']['time']} | "
              f"{'/'.join(sorted({x.get('airline','?') for x in t}))} | {len(t)-1} esc | "
              + " ".join(x['arrival_airport']['id'] for x in t[:-1]))
    print("insights:", d.get("price_insights", {}).get("typical_price_range"))
# Perna 1: BSB -> hubs, ida e volta (chega 18/07, volta 24/07 após pernoite na volta)
show("BSB<->HUB RT 18/07-24/07", departure_id="BSB", arrival_id="PTY,BOG,MIA,SDQ,LIM", outbound_date="2027-07-18", return_date="2027-07-24", type=1)
# Perna 2: HUB -> PUJ ida e volta 19/07-23/07 (volta após 17h)
for h in ["PTY", "BOG", "MIA"]:
    show(f"{h}<->PUJ RT 19-23/07", departure_id=h, arrival_id="PUJ", outbound_date="2027-07-19", return_date="2027-07-23", type=1, return_times="17,23")
# Reformulação: voar para Santo Domingo e ir de van (2h30)
show("BSB<->SDQ RT 18-23/07", departure_id="BSB", arrival_id="SDQ", outbound_date="2027-07-18", return_date="2027-07-23", type=1, return_times="17,23")
# Referência: direto BSB<->PUJ ida 18/07 (mesmo dia de hoje)
show("BSB<->PUJ RT 18-23/07 referencia", departure_id="BSB", arrival_id="PUJ", outbound_date="2027-07-18", return_date="2027-07-23", type=1, return_times="17,23")
