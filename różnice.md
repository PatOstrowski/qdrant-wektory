Najprościej rzecz ujmując, różnica między tymi metodami sprowadza się do tego, **jak definiujemy "podobieństwo" w przestrzeni**. Wyobraź sobie, że wektory to punkty na mapie (lub strzałki wychodzące ze środka mapy). Każda metryka patrzy na te strzałki w zupełnie inny sposób.

Oto zestawienie różnic w formie czytelnych analogii i tabeli, które świetnie nadają się do podsumowania w Twoim raporcie:

### 1. Podobieństwo Kosinusowe (Cosine Similarity)

- **Jak to działa:** Mierzy wyłącznie **kąt** między dwiema strzałkami, całkowicie ignorując ich długość.
- **Analogia:** Wyobraź sobie dwie osoby stojące na środku placu. Jedna wskazuje palcem na jabłko leżące metr od niej, a druga wskazuje na słońce, oddalone o miliony kilometrów. Jeśli wskazują w _dokładnie tym samym kierunku_, metryka Kosinusowa uzna, że robią w 100% to samo (wynik bliski $1.0$).
- **Zastosowanie:** Standard branżowy dla tekstów (NLP). Skupia się na intencji i proporcjach, a nie na objętości danych.

### 2. Odległość Euklidesowa (Euclidean Distance / $L_2$)

- **Jak to działa:** Mierzy fizyczną, geometryczną odległość w linii prostej między końcami dwóch strzałek (punktami).
- **Analogia:** Odległość mierzona "w locie ptaka" lub od linijki. Jeśli jabłko jest metr od Ciebie, a słońce miliony kilometrów, to Euklides uzna je za ekstremalnie odległe (zupełnie niepodobne), mimo że leżą w tej samej linii.
- **Zastosowanie:** Rozpoznawanie obrazów (Computer Vision), analiza danych o podobnej skali (np. rekomendacje na podstawie wieku i zarobków).

### 3. Odległość Manhattan (Cityblock / $L_1$)

- **Jak to działa:** Podobnie jak Euklidesowa, mierzy dystans między punktami, ale nie pozwala iść na skróty (po przekątnej). Wymaga poruszania się równolegle do osi układu współrzędnych.
- **Analogia:** Taksówka jadąca przez Nowy Jork. Nie może przejechać po przekątnej przez budynki (w locie ptaka) – musi jechać po kwadratowej siatce ulic.
- **Zastosowanie:** Użyteczna w bardzo wysokich wymiarach (np. tysiące cech), gdzie Euklides zaczyna tracić sens z powodu rozmycia matematycznego (tzw. "przekleństwo wielowymiarowości"). Mniej wrażliwa na pojedyncze odchylenia niż Euklides.

### 4. Iloczyn Skalarny (Dot Product)

- **Jak to działa:** Mierzy zarówno kąt (kierunek), jak i całkowitą "wielkość" (moduł) obu wektorów.
- **Analogia:** Wyobraź sobie wektor jako siłę wiatru. Iloczyn skalarny to pytanie: _"Jak mocno wiatr wieje w moim kierunku?"_. Jeśli wiatr wieje idealnie w Twoją stronę (kąt), ale jest słaby, wynik będzie mały. Jeśli wieje lekko w bok, ale to huragan, wynik będzie olbrzymi.
- **Zastosowanie:** Silniki rekomendacji. Jeśli znormalizujemy wektory (sprawimy, że wszystkie strzałki mają długość 1), Dot Product działa dokładnie tak samo jak Cosine. Dla nieznormalizowanych wektorów potrafi faworyzować dokumenty "krzykliwe" (posiadające bardzo duże wartości cech).

---

### Szybkie podsumowanie w tabeli

| Metryka         | Co mierzy?                      | Co oznacza wynik?                         | Zależność od wielkości wektora      |
| --------------- | ------------------------------- | ----------------------------------------- | ----------------------------------- |
| **Kosinusowa**  | Kąt                             | Im bliżej $1.0$, tym większe podobieństwo | Ignoruje wielkość (tylko proporcje) |
| **Euklidesowa** | Fizyczny dystans (linia prosta) | Im mniejszy (bliżej $0$), tym bliżej      | Bardzo wrażliwa na wielkość         |
| **Manhattan**   | Fizyczny dystans (siatka osi)   | Im mniejszy (bliżej $0$), tym bliżej      | Bardzo wrażliwa na wielkość         |
| **Dot Product** | Kąt + Wielkość                  | Im wyższy, tym większe "nakładanie się"   | Najbardziej faworyzuje duże wektory |

W Twoim eksperymencie te różnice widać było jak na dłoni – _God of War_ wygrał w proporcjach (Kosinus), _Elden Ring_ wygrał siłą cech (Dot), a _Hollow Knight_ fizyczną bliskością na mapie (Euklides/Manhattan)!

| Metryka                               | Kiedy stosować (Zalecane)                                                                              | Kiedy UNIKAĆ (Odradzane)                                                                            | Przykłady z życia (Systemy IT)                                               |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| **Podobieństwo Kosinusowe (Cosine)**  | Główne narzędzie w NLP. Gdy liczy się "temat/intencja", a nie długość tekstu. Standard dla modeli LLM. | Gdy absolutna wielkość parametrów jest kluczowa (np. konkretne zarobki, a nie tylko profil).        | Wyszukiwarki semantyczne, Systemy RAG, Grupowanie tekstów.                   |
| **Odległość Euklidesowa (Euclidean)** | Przy danych przestrzennych, numerycznych, o tej samej skali (lub ustandaryzowanych).                   | W tekstach (NLP) oraz przy potężnej liczbie wymiarów (>1000) z powodu rozmycia dystansu.            | Computer Vision, Systemy GIS, Klasyczne algorytmy ML (np. k-NN).             |
| **Odległość Manhattan (Manhattan)**   | Przy dużej liczbie wymiarów, aby uniknąć karania za pojedyncze skrajne odchylenia.                     | Gdy relacje układają się "po skosie" w matematycznej przestrzeni cech.                              | Optymalizacja tras logistycznych, Analiza tabel z szumem, Detekcja anomalii. |
| **Iloczyn Skalarny (Dot Product)**    | Gdy zależy nam i na profilu (kąt), i na "sile/popularności" (wielkość wektora).                        | Gdy chcemy unikać faworyzowania "najcięższych" rekordów, a skupić się tylko na dopasowaniu profilu. | Silniki rekomendacji (Netflix, YouTube), Wyświetlanie reklam.                |
