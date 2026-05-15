from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams, PointStruct


print("Nawiązywanie połączenia z bazą Qdrant na Dockerze...")
client = QdrantClient(url="http://localhost:6333")


VECTOR_SIZE = 10

# Kolejność wymiarów: [Akcja, RPG, Strategia, OpenWorld, Multi, Kreatywność, Realizm, Trudność, Atmosfera, Esport]
data = [
    {"id": 1, "text": "The Witcher 3: Wild Hunt – Epicka gra RPG, w której Geralt przemierza mroczny świat fantasy, tropiąc potwory i podejmując trudne moralnie decyzje.", "vec": [0.8, 1.0, 0.4, 1.0, 0.0, 0.2, 0.3, 0.6, 0.7, 0.0]},
    {"id": 2, "text": "Minecraft – Kreatywna sandboxowa gra pozwalająca budować, eksplorować i przetrwać w nieskończonym świecie z bloków.", "vec": [0.3, 0.4, 0.5, 1.0, 0.8, 1.0, 0.1, 0.3, 0.2, 0.1]},
    {"id": 3, "text": "Grand Theft Auto V – Dynamiczna gra akcji przedstawiająca losy trzech przestępców działających w ogromnym otwartym mieście.", "vec": [0.9, 0.5, 0.3, 1.0, 0.9, 0.3, 0.8, 0.5, 0.4, 0.2]},
    {"id": 4, "text": "Cyberpunk 2077 – Futurystyczne RPG osadzone w Night City, gdzie technologia i korporacje kontrolują życie mieszkańców.", "vec": [0.8, 0.9, 0.3, 0.9, 0.0, 0.2, 0.5, 0.5, 0.6, 0.0]},
    {"id": 5, "text": "League of Legends – Popularna gra MOBA oparta na drużynowych starciach strategicznych między bohaterami o unikalnych umiejętnościach.", "vec": [0.8, 0.6, 0.9, 0.1, 1.0, 0.1, 0.0, 0.9, 0.2, 1.0]},
    {"id": 6, "text": "Counter-Strike 2 – Taktyczna strzelanka multiplayer skupiająca się na rywalizacji terrorystów i antyterrorystów.", "vec": [0.9, 0.1, 0.8, 0.1, 1.0, 0.0, 0.8, 0.9, 0.3, 1.0]},
    {"id": 7, "text": "Fortnite – Kolorowa gra battle royale łącząca dynamiczną walkę z budowaniem konstrukcji obronnych.", "vec": [0.9, 0.2, 0.6, 0.8, 1.0, 0.9, 0.1, 0.7, 0.1, 0.8]},
    {"id": 8, "text": "Red Dead Redemption 2 – Filmowa przygoda o życiu gangów na Dzikim Zachodzie pełna emocjonujących misji i pięknych krajobrazów.", "vec": [0.7, 0.8, 0.3, 1.0, 0.6, 0.2, 0.9, 0.6, 0.5, 0.1]},
    {"id": 9, "text": "Elden Ring – Wymagające RPG akcji oferujące ogromny świat fantasy i trudne pojedynki z potężnymi przeciwnikami.", "vec": [1.0, 0.9, 0.4, 1.0, 0.4, 0.1, 0.2, 1.0, 0.8, 0.2]},
    {"id": 10, "text": "FIFA 25 – Sportowa symulacja piłki nożnej umożliwiająca rozgrywanie meczów ulubionymi drużynami z całego świata.", "vec": [0.7, 0.3, 0.6, 0.0, 1.0, 0.1, 0.9, 0.7, 0.1, 0.9]},
    {"id": 11, "text": "Call of Duty: Warzone – Intensywna strzelanka battle royale stawiająca na szybkie starcia i współpracę drużynową.", "vec": [1.0, 0.2, 0.5, 0.9, 1.0, 0.1, 0.7, 0.7, 0.4, 0.7]},
    {"id": 12, "text": "The Sims 4 – Symulator życia pozwalający tworzyć postacie, budować domy i kierować codziennością Simów.", "vec": [0.1, 0.5, 0.4, 0.3, 0.2, 0.9, 0.8, 0.2, 0.1, 0.0]},
    {"id": 13, "text": "Valorant – Taktyczna strzelanka łącząca precyzyjną rozgrywkę FPS z unikalnymi zdolnościami agentów.", "vec": [0.9, 0.2, 0.9, 0.1, 1.0, 0.1, 0.3, 0.9, 0.2, 1.0]},
    {"id": 14, "text": "God of War Ragnarök – Widowiskowa gra akcji opowiadająca o Kratosie i jego synu walczących z nordyckimi bogami.", "vec": [1.0, 0.7, 0.3, 0.6, 0.0, 0.1, 0.2, 0.7, 0.6, 0.0]},
    {"id": 15, "text": "Hollow Knight – Klimatyczna metroidvania z ręcznie rysowanym światem pełnym tajemnic i wymagających przeciwników.", "vec": [0.8, 0.6, 0.4, 0.7, 0.0, 0.1, 0.1, 0.9, 0.8, 0.0]},
    {"id": 16, "text": "Among Us – Imprezowa gra multiplayer, w której gracze próbują odkryć oszusta sabotującego misję załogi.", "vec": [0.2, 0.1, 0.9, 0.2, 1.0, 0.1, 0.4, 0.4, 0.5, 0.3]},
    {"id": 17, "text": "Resident Evil 4 – Survival horror pełen napięcia, walki z mutantami i mrocznej atmosfery.", "vec": [0.9, 0.3, 0.3, 0.3, 0.0, 0.1, 0.6, 0.7, 1.0, 0.0]},
    {"id": 18, "text": "World of Warcraft – Kultowe MMORPG umożliwiająca eksplorację fantastycznego świata i wspólne przygody online.", "vec": [0.7, 1.0, 0.7, 1.0, 1.0, 0.3, 0.1, 0.8, 0.4, 0.6]},
    {"id": 19, "text": "Rocket League – Zwariowane połączenie piłki nożnej i wyścigów samochodowych z dynamiczną rozgrywką multiplayer.", "vec": [0.9, 0.1, 0.6, 0.1, 1.0, 0.1, 0.5, 0.9, 0.1, 0.9]},
    {"id": 20, "text": "Stardew Valley – Relaksująca gra o prowadzeniu farmy, rozwijaniu relacji i odkrywaniu urokliwej wioski.", "vec": [0.2, 0.7, 0.6, 0.5, 0.4, 0.9, 0.3, 0.3, 0.1, 0.0]},
]


metrics = {
    "kolekcja_cosine": Distance.COSINE,
    "kolekcja_euclid": Distance.EUCLID,
    "kolekcja_dot": Distance.DOT,
    "kolekcja_manhattan": Distance.MANHATTAN
}

print("Tworzenie kolekcji i wgrywanie gier...")
for name, dist in metrics.items():

    if client.collection_exists(collection_name=name):
        client.delete_collection(collection_name=name)
        
    client.create_collection(
        collection_name=name,
        vectors_config=VectorParams(size=VECTOR_SIZE, distance=dist)
    )
    

    points = [
        PointStruct(id=item["id"], vector=item["vec"], payload={"text": item["text"]})
        for item in data
    ]
    client.upsert(collection_name=name, points=points)


print("\nRozpoczynam eksperyment wyszukiwania...\n")

# Szukamy czegoś dla fana gier w stylu "Souls-like" (np. Elden Ring, Wiedźmin)
# Wysokie wartości w: Akcja, RPG, OpenWorld, Trudność, Atmosfera
query_vector = [0.9, 0.8, 0.2, 0.8, 0.0, 0.1, 0.5, 0.9, 0.9, 0.0]
query_text = "Mroczna, bardzo trudna gra RPG dla jednego gracza z otwartym światem"

print(f"--- ZAPYTANIE ---")
print(f"Intencja: '{query_text}'")
print(f"Wektor wejściowy: {query_vector}\n")


for name, dist in metrics.items():
    res = client.query_points(collection_name=name, query=query_vector, limit=3).points
    print(f"=== Wyniki dla metryki: {dist.name.upper()} ===")
    for idx, r in enumerate(res):
        print(f" {idx+1}. Zgodność (score): {r.score:.4f} | {r.payload['text']}")
    print()