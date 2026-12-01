<p align="center"><img src="icons/icon-192.png" width="96" alt="Logo de Vatímetre"></p>

# Vatímetre

Mesura la potència en exercicis de pes lliure (press de banca, esquat, pes mort…) des del mòbil. Té dues maneres de fer-ho, i l'app les compara:

- **Perfil força-velocitat-potència** a partir d'un test de repeticions fins a la fallida (1RM) i de les repeticions fetes en blocs de 5 s. Reprodueix exactament els càlculs de l'Excel de referència de la pràctica.
- **Càmera en temps real**: segueix el disc de la barra i calcula la potència de cada repetició.
- **Validació**: compara les dues potències per a cada %1RM, superposa els perfils i genera un informe en PDF.

Feta per a una pràctica de cinesiologia. Un sol fitxer HTML, sense llibreries ni servidor. Les dades es desen al navegador de cada dispositiu i no s'envien enlloc.

## Com obrir-la
- Al mòbil, obre l'adreça de GitHub Pages del repositori. La càmera només funciona amb `https://`.
- Per instal·lar-la com una app: menú del navegador → «Afegeix a la pantalla d'inici». Un cop oberta, funciona sense connexió.
- A l'ordinador: `python -m http.server` en aquesta carpeta i obre `http://localhost:8000`.

## Com col·locar la càmera
1. Mòbil en un **trípode fix**, de costat i **perpendicular** al moviment, a l'altura de la barra i a 2-3 m.
2. **Sempre al mateix lloc**: marca a terra la posició del trípode. No el moguis ni facis zoom després de calibrar.
3. Tot el recorregut del disc ha de quedar dins la imatge, amb marge per dalt i per baix.
4. El disc s'ha de veure sencer (sense mans, roba ni el spotter al davant), amb bona llum i, si pot ser, sobre un fons que contrasti.
5. Mesura el diàmetre real del disc (els olímpics de 20 i 25 kg fan 45 cm) i escriu-lo a l'app.
6. Calibra amb la barra quieta: toca el centre del disc, prem «Ajustar a la vora» (o ajusta la mida a mà) i confirma. Si el cercle verd segueix el disc, ja està.

L'app converteix píxels en metres amb l'escala *m/píxel = diàmetre real / diàmetre en píxels*. Com que la referència és el mateix disc, l'escala és correcta mentre el disc es mogui en el seu pla; per això la càmera ha d'estar perpendicular.

## Protocol
1. **Subjectes**: crea el subjecte i una sessió (data i exercici).
2. **Perfil**: pes i repeticions fins a la fallida (6 com a màxim) per estimar el 1RM. Mesura l'amplitud del moviment i, per a cada %1RM (30, 50, 70 i 90 %), compta les repeticions fetes en 5 s.
3. **Càmera**: per a cada %1RM, tria'l, escriu la càrrega real de la barra, obre la càmera, calibra i prem «Iniciar bloc de 5 s» (compte enrere 3, 2, 1 i «Ja!» amb so i vibració). Revisa el resultat i desa'l a la sessió.
4. **Validació**: diferència entre la potència del test i la de la càmera (verd per sota del 5 %, groc del 5 al 10 %, vermell per sobre del 10 %), perfils superposats amb 3 o més %1RM, i informe en PDF.

Si la càmera en directe va justa, grava el bloc amb la càmera del mòbil i analitza'l després amb «Vídeo gravat». Es pot reproduir a 0,25× o 0,5× sense perdre precisió, perquè es fa servir el temps de cada fotograma.

## Com validar-la amb l'Excel
1. **Subjectes → «Carregar exemple de validació»** carrega les dades de l'Excel (press banca, 110 kg × 11 reps, D = 0,35 m, 5 s) i comprova 37 valors: les 10 estimacions del 1RM, el 1RM, els 4 punts amb 5 columnes cadascun i el perfil.
2. Amb dades pròpies: entra els mateixos números a l'Excel i a l'app i compara el 1RM, la taula de %1RM i la taula de punts. Coincideixen als 2 decimals.
3. **Perfil**: a l'Excel, la paràbola potència-velocitat i el pendent de la recta estan escrits a mà, i la intercepció de la recta només fa servir els dos primers punts. L'opció «Coeficients escrits a mà» ho replica (exemple: 411,51 W a 2,17 m/s i 97,61 kg). L'ajust de l'app amb les dades (mínims quadrats) dona 404,71 W a 0,87 m/s i 97,26 kg.

## Proves
Vídeo sintètic `proves/video-sintetic.mp4` (es genera amb `proves/video_sintetic.py`; cal ffmpeg): disc de 45 cm, amplitud de 35 cm, pujada de 0,6 s, 100 kg.

| Mesura | Valor real | App |
|---|---|---|
| Escala | 5,00 mm/px | 5,00 mm/px (ajust automàtic) |
| Repeticions en 5 s | 2 | 2 |
| Amplitud | 35,0 cm | 35,0 / 34,9 cm |
| Temps de pujada | 0,60 s | 0,60 s |
| Velocitat mitjana | 0,583 m/s | 0,58 m/s |
| Potència de la pujada | 571,7 W | 570,9 W (−0,1 %) |
| Potència del bloc | 137,2 W | 137,0 W (−0,1 %) |
| Velocitat pic | 0,92 m/s | 0,90-0,98 m/s (la mesura més sorollosa) |

## Com funciona
- **Seguiment**: comparació de plantilla (suma de diferències absolutes) del disc en escala de grisos a 640 px d'amplada, amb predicció de la posició i precisió subpíxel. La qualitat és la semblança amb la plantilla; per sota del 30 % el disc es considera perdut.
- **Temps**: el de cada fotograma (`requestVideoFrameCallback`), no una freqüència fixa.
- **Suavitzat**: Savitzky-Golay de 5 punts. Velocitat per diferència central de ±2 fotogrames.
- **Repeticions**: màxims i mínims de l'altura del disc amb una amplitud mínima (10 cm per defecte). La pujada comença i acaba quan la velocitat creua 0,03 m/s. Les repeticions amb menys del 60 % de l'amplitud màxima del bloc es descarten com a parcials.
- **Fórmules**: W = càrrega × 9,8 × D. Potència de la repetició = W / temps de pujada. Potència pic = càrrega × 9,8 × velocitat pic (sense acceleració, com l'Excel). Potència del bloc = reps × càrrega × 9,8 × D / durada (la mateixa fórmula que l'Excel).
- **Per què hi ha dues potències**: l'Excel divideix pels 5 s del bloc (pujada i baixada), i la potència de cada repetició només pel temps de pujada. Per això la mitjana de les repeticions sempre surt més alta; la que es pot comparar amb l'Excel és la potència del bloc.

## Marca
Els colors són els dels discos de competició: vermell 25 kg (`#D42A2F`), blau 20 kg (`#2257B8`), groc 15 kg (`#E9AE14`) i verd 10 kg (`#2E9E5B`), sobre magnesi (`#F1F2EF`) i goma (`#1C1F22`). Cada %1RM es pinta amb el color del disc que li correspon pel pes: 30 % verd, 50 % groc, 70 % blau, 90 % vermell. El logo és un disc amb la paràbola de potència i el punt de potència màxima. Tipografia: [Archivo](https://fonts.google.com/specimen/Archivo), ampla per als títols i les xifres.
