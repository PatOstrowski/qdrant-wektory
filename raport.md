1. Metryka: DOT (Iloczyn Skalarny)

Zasada: Suma iloczynów poszczególnych wymiarów.

Wzór to: $\sum_{i=1}^{10} (A_i \times B_i)$.

Jak czytać score: Im wyższy, tym lepszy. Nie ma górnego limitu.

Dlaczego wynik wynosi ponad 4? Bierzemy wartość cechy zapytania i mnożymy przez wartość cechy w grze, a potem to dodajemy. Jeśli gra ma wysokie oceny w wielu kategoriach, wynik leci w kosmos.Kto wygrał i dlaczego? Elden Ring (score: 4.23). Zobacz na wektor Elden Ring: [1.0, 0.9, 0.4, 1.0...]. Ta gra ma aż trzy "jedynki" i same wysokie oceny. Iloczyn skalarny faworyzuje tzw. wektory o dużej "magnitudzie" (wielkości). Elden Ring wygrał tutaj, ponieważ jest matematycznie "najcięższą" i najbardziej napakowaną cechami grą w Twoim zestawieniu.

=== Wyniki dla metryki: DOT ===

1.  Zgodność (score): 4.2300 | Elden Ring – Wymagające RPG akcji oferujące ogromny świat fantasy i trudne pojedynki z potężnymi przeciwnikami.
2.  Zgodność (score): 3.7400 | The Witcher 3: Wild Hunt – Epicka gra RPG, w której Geralt przemierza mroczny świat fantasy, tropiąc potwory i podejmując trudne moralnie decyzje.
3.  Zgodność (score): 3.5900 | Red Dead Redemption 2 – Filmowa przygoda o życiu gangów na Dzikim Zachodzie pełna emocjonujących misji i pięknych krajobrazów.

4.  Metryka: COSINE (Podobieństwo Kosinusowe)

Zasada: Bada tylko i wyłącznie kąt między wektorami, całkowicie ignorując ich wielkość.

Wzór zawiera dzielenie przez wielkość wektora, co powoduje tzw. normalizację.

Jak czytać score: Im wyższy, tym lepszy. Zawsze mieści się w przedziale od $-1.0$ do $1.0$.

Wynik $1.0$ oznacza identyczny kierunek.Kto wygrał i dlaczego? God of War (0.9719). Kosinus zauważył, że proporcje w Twoim zapytaniu (dużo akcji, dużo RPG, mało strategii, średni świat) idealnie odpowiadają proporcjom God of War. Kosinus "ukarał" Elden Ring za to, że Elden Ring miał wymaksowane wartości (np. 1.0 w OpenWorld, podczas gdy Ty szukałeś świata na 0.8), więc wektor skręcił w nieco inną stronę. To dlatego w tekstowym NLP zawsze używa się Kosinusa – szuka on profilu/intencji, a nie "największego wyrazu".

=== Wyniki dla metryki: COSINE ===

1.  Zgodność (score): 0.9719 | God of War Ragnarök – Widowiskowa gra akcji opowiadająca o Kratosie i jego synu walczących z nordyckimi bogami.
2.  Zgodność (score): 0.9697 | Hollow Knight – Klimatyczna metroidvania z ręcznie rysowanym światem pełnym tajemnic i wymagających przeciwników.
3.  Zgodność (score): 0.9640 | Cyberpunk 2077 – Futurystyczne RPG osadzone w Night City, gdzie technologia i korporacje kontrolują życie mieszkańców.

4.  Metryka: EUCLID (Odległość Euklidesowa)

Zasada: Odległość w linii prostej między dwoma punktami w 10-wymiarowej przestrzeni (rozszerzone Twierdzenie Pitagorasa).

Wzór to: $\sqrt{\sum_{i=1}^{10} (A_i - B_i)^2}$.

Jak czytać score: Im NIŻSZY, tym lepszy!

Wynik 0.0 oznaczałby idealne trafienie. Wyniki powyżej 1 są normalne, bo to dosłowna fizyczna odległość (np. w centymetrach).Kto wygrał i dlaczego? Hollow Knight (0.5196). Hollow Knight wygrał, ponieważ suma różnic między Twoimi oczekiwaniami a jego cechami była najmniejsza. Zauważ odwrócenie rankingu w stosunku do God of War z Kosinusa! Hollow Knight w przestrzeni punktowej leżał nieco bliżej (0.51 jednostki) od Twojego punktu zapytania niż Kratos (0.53 jednostki).

=== Wyniki dla metryki: EUCLID ===

1.  Zgodność (score): 0.5196 | Hollow Knight – Klimatyczna metroidvania z ręcznie rysowanym światem pełnym tajemnic i wymagających przeciwników.
2.  Zgodność (score): 0.5385 | God of War Ragnarök – Widowiskowa gra akcji opowiadająca o Kratosie i jego synu walczących z nordyckimi bogami.
3.  Zgodność (score): 0.5477 | Cyberpunk 2077 – Futurystyczne RPG osadzone w Night City, gdzie technologia i korporacje kontrolują życie mieszkańców.

4.  Metryka: MANHATTAN (Odległość Miejska)

Zasada: Odległość "po siatce" (jak chodzenie po ulicach Nowego Jorku). Nie możemy iść na skróty.

Wzór to suma wartości bezwzględnych różnic: $\sum_{i=1}^{10} |A_i - B_i|$.

Jak czytać score: Podobnie jak w Euklidesie – im NIŻSZY wynik, tym lepszy.

Zawsze jest większy lub równy odległości Euklidesowej.Dlaczego wynik wynosi np. 1.1? Wyobraź sobie, że w wymiarze "Trudność" pomyliłeś się z grą o $0.2$, w "Akcja" o $0.3$, a w "RPG" o $0.6$. Sumując te błędy ($0.2 + 0.3 + 0.6$), otrzymujesz całkowity dystans wynoszący $1.1$.Ranking na czele jest podobny do Euklidesa, co w przestrzeniach o mniejszej liczbie wymiarów (jak 10) jest zjawiskiem powszechnym i poprawnym.

=== Wyniki dla metryki: MANHATTAN ===

1.  Zgodność (score): 1.1000 | Hollow Knight – Klimatyczna metroidvania z ręcznie rysowanym światem pełnym tajemnic i wymagających przeciwników.
2.  Zgodność (score): 1.2000 | Cyberpunk 2077 – Futurystyczne RPG osadzone w Night City, gdzie technologia i korporacje kontrolują życie mieszkańców.
3.  Zgodność (score): 1.3000 | God of War Ragnarök – Widowiskowa gra akcji opowiadająca o Kratosie i jego synu walczących z nordyckimi bogami.
