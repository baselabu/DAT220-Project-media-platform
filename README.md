# Sosial Medieplattform

Dette prosjektet er en sosial medieplattform med en database og webgrensesnitt.

## Prosjektbeskrivelse

Plattformen lar brukere opprette profiler, følge andre brukere, dele innlegg, kommentere, like og delta i andre sosiale aktiviteter.

## Funksjonalitet

- Brukerregistrering og -administrasjon
- Innlegg med tekst og bilder
- Kommentarer på innlegg
- Likes på innlegg og kommentarer
- Følge andre brukere
- Interessegrupper

## Teknisk implementasjon

- Database: SQLite
- Webapplikasjon: Flask
- Frontend: HTML, CSS, JavaScript

## Installasjon

1. Klone prosjektet
2. Installer avhengigheter: `pip install -r requirements.txt`
3. Initialiser databasen: `python init_db.py`
4. Start applikasjonen: `python app.py`

## Databasestruktur

Databasen består av følgende tabeller:

- Users (brukere)
- Posts (innlegg)
- Comments (kommentarer)
- Likes (likes)
- Follows (følgere)
- Interests (interesser)
- UserInterests (brukerinteresser)
