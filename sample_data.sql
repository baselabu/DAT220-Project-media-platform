-- Legger til testbrukere
INSERT INTO users (
        username,
        email,
        password_hash,
        full_name,
        bio,
        profile_picture
    )
VALUES (
        'johndoe',
        'john@example.com',
        'pbkdf2:sha256:150000$abc123',
        'John Doe',
        'Jeg elsker å reise og fotografere.',
        'profile1.jpg'
    ),
    (
        'janedoe',
        'jane@example.com',
        'pbkdf2:sha256:150000$def456',
        'Jane Doe',
        'Matentusiast og yogainstruktør.',
        'profile2.jpg'
    ),
    (
        'mikebrown',
        'mike@example.com',
        'pbkdf2:sha256:150000$ghi789',
        'Mike Brown',
        'Teknologielsker og programmerer.',
        'profile3.jpg'
    ),
    (
        'sarahsmith',
        'sarah@example.com',
        'pbkdf2:sha256:150000$jkl012',
        'Sarah Smith',
        'Forfatter og bokelsker.',
        'profile4.jpg'
    ),
    (
        'alexjohnson',
        'alex@example.com',
        'pbkdf2:sha256:150000$mno345',
        'Alex Johnson',
        'Musiker og komponist.',
        'profile5.jpg'
    ),
    (
        'emilywilson',
        'emily@example.com',
        'pbkdf2:sha256:150000$pqr678',
        'Emily Wilson',
        'Digital kunstner og designer.',
        'profile6.jpg'
    ),
    (
        'davidmiller',
        'david@example.com',
        'pbkdf2:sha256:150000$stu901',
        'David Miller',
        'Sportsinteressert og trener.',
        'profile7.jpg'
    ),
    (
        'oliviagarcia',
        'olivia@example.com',
        'pbkdf2:sha256:150000$vwx234',
        'Olivia Garcia',
        'Miljøaktivist og forsker.',
        'profile8.jpg'
    ),
    (
        'williamtaylor',
        'william@example.com',
        'pbkdf2:sha256:150000$yz0123',
        'William Taylor',
        'Filmskaper og historieforteller.',
        'profile9.jpg'
    ),
    (
        'sophialee',
        'sophia@example.com',
        'pbkdf2:sha256:150000$abc456',
        'Sophia Lee',
        'Reiseblogger og fotograf.',
        'profile10.jpg'
    );
-- Legger til interesser
INSERT INTO interests (name, description)
VALUES (
        'Fotografi',
        'Alt om fotografering, kameraer og bilderedigering.'
    ),
    (
        'Matlaging',
        'Oppskrifter, matlagingsteknikker og kulinariske opplevelser.'
    ),
    (
        'Teknologi',
        'Programvare, maskinvare og teknologiske nyvinninger.'
    ),
    (
        'Litteratur',
        'Bøker, forfattere og litterære diskusjoner.'
    ),
    (
        'Musikk',
        'Alle sjangre, instrumenter og musikkproduksjon.'
    ),
    (
        'Kunst',
        'Maleri, skulptur, digital kunst og kunsthistorie.'
    ),
    (
        'Sport',
        'Alle typer sportsaktiviteter og trening.'
    ),
    (
        'Miljø',
        'Miljøvern, bærekraft og klimaendringer.'
    ),
    ('Film', 'Filmer, regissører og filmproduksjon.'),
    (
        'Reise',
        'Reisemål, reiseerfaringer og reisetips.'
    );
-- Kobler brukere til interesser
INSERT INTO user_interests (user_id, interest_id)
VALUES (1, 1),
    (1, 10),
    -- John: Fotografi, Reise
    (2, 2),
    (2, 7),
    -- Jane: Matlaging, Sport
    (3, 3),
    (3, 5),
    -- Mike: Teknologi, Musikk
    (4, 4),
    (4, 6),
    -- Sarah: Litteratur, Kunst
    (5, 5),
    (5, 9),
    -- Alex: Musikk, Film
    (6, 6),
    (6, 3),
    -- Emily: Kunst, Teknologi
    (7, 7),
    (7, 2),
    -- David: Sport, Matlaging
    (8, 8),
    (8, 10),
    -- Olivia: Miljø, Reise
    (9, 9),
    (9, 4),
    -- William: Film, Litteratur
    (10, 10),
    (10, 1),
    -- Sophia: Reise, Fotografi
    (1, 3),
    (2, 4),
    (3, 6),
    (4, 8),
    (5, 10),
    (6, 1),
    (7, 5),
    (8, 9),
    (9, 2),
    (10, 7);
-- Legger til følgere
INSERT INTO follows (follower_id, followed_id)
VALUES (1, 2),
    (1, 3),
    (1, 4),
    -- John følger Jane, Mike, Sarah
    (2, 1),
    (2, 5),
    (2, 6),
    -- Jane følger John, Alex, Emily
    (3, 1),
    (3, 2),
    (3, 7),
    -- Mike følger John, Jane, David
    (4, 2),
    (4, 8),
    (4, 9),
    -- Sarah følger Jane, Olivia, William
    (5, 3),
    (5, 4),
    (5, 10),
    -- Alex følger Mike, Sarah, Sophia
    (6, 1),
    (6, 5),
    (6, 7),
    -- Emily følger John, Alex, David
    (7, 2),
    (7, 6),
    (7, 8),
    -- David følger Jane, Emily, Olivia
    (8, 3),
    (8, 7),
    (8, 9),
    -- Olivia følger Mike, David, William
    (9, 4),
    (9, 8),
    (9, 10),
    -- William følger Sarah, Olivia, Sophia
    (10, 1),
    (10, 5),
    (10, 9);
-- Sophia følger John, Alex, William
-- Legger til innlegg
INSERT INTO posts (user_id, content, image_url)
VALUES (
        1,
        'Delte noen nye bilder fra min siste reise til Norge. Fantastisk natur!',
        'norway_trip.jpg'
    ),
    (
        2,
        'Prøvde en ny oppskrift på hjemmelaget pasta i dag. Så deilig!',
        'homemade_pasta.jpg'
    ),
    (
        3,
        'Sjekk ut denne nye teknologien jeg jobber med. Spennende tider!',
        'new_tech.jpg'
    ),
    (
        4,
        'Nettopp ferdig med å lese en fantastisk bok. Anbefales!',
        'book_review.jpg'
    ),
    (
        5,
        'Deler min nyeste komposisjon. Tilbakemeldinger ønskes!',
        'new_music.mp3'
    ),
    (
        6,
        'Her er mitt siste kunstprosjekt. Inspirert av naturen.',
        'art_project.jpg'
    ),
    (
        7,
        'Trente maraton i dag. Personlig rekord!',
        'marathon.jpg'
    ),
    (
        8,
        'Viktig artikkel om klimaendringer. Vi må handle nå!',
        'climate_article.jpg'
    ),
    (
        9,
        'Sniktitt på min nye kortfilm. Premiere neste måned!',
        'short_film.jpg'
    ),
    (
        10,
        'Bilder fra min reise til Japan. En utrolig opplevelse!',
        'japan_trip.jpg'
    ),
    (
        1,
        'Testet et nytt kamera i dag. Bildekvaliteten er utrolig!',
        'new_camera.jpg'
    ),
    (
        2,
        'Min favoritt smoothie-oppskrift for sommeren.',
        'summer_smoothie.jpg'
    ),
    (
        3,
        'Tanker om fremtiden for kunstig intelligens.',
        NULL
    ),
    (
        4,
        'Bokanbefalinger for høsten. Hva leser du?',
        NULL
    ),
    (
        5,
        'Lyttet til denne artisten hele dagen. Så talentfull!',
        'artist_photo.jpg'
    );
-- Legger til kommentarer
INSERT INTO comments (post_id, user_id, content)
VALUES (1, 2, 'Nydelige bilder! Hvor i Norge var dette?'),
    (1, 3, 'Wow, jeg må besøke Norge snart!'),
    (2, 1, 'Ser deilig ut! Kan du dele oppskriften?'),
    (
        2,
        4,
        'Jeg elsker hjemmelaget pasta. Prøv med basilikum neste gang!'
    ),
    (
        3,
        5,
        'Fascinerende! Fortell mer om dette prosjektet.'
    ),
    (
        3,
        6,
        'Dette ser lovende ut. Er det open source?'
    ),
    (
        4,
        7,
        'Hvilken bok var det? Jeg trenger nye lesetips.'
    ),
    (
        4,
        8,
        'Jeg leste den også! Helt enig i din vurdering.'
    ),
    (5, 9, 'Fantastisk melodi! Jeg elsker rytmen.'),
    (
        5,
        10,
        'Du er så talentfull! Gleder meg til å høre mer.'
    ),
    (
        6,
        1,
        'Vakkert arbeid! Hvilke materialer brukte du?'
    ),
    (7, 2, 'Gratulerer med ny rekord! Imponerende.'),
    (8, 3, 'Viktig tema. Takk for at du deler dette.'),
    (
        9,
        4,
        'Ser spennende ut! Hvor kan vi se premieren?'
    ),
    (
        10,
        5,
        'Japan står på min bucketlist! Noen spesifikke anbefalinger?'
    );
-- Legger til likes
INSERT INTO likes (user_id, post_id)
VALUES (2, 1),
    (3, 1),
    (4, 1),
    (5, 1),
    -- Likes på Johns første innlegg
    (1, 2),
    (3, 2),
    (5, 2),
    (7, 2),
    -- Likes på Janes første innlegg
    (1, 3),
    (2, 3),
    (4, 3),
    (6, 3),
    -- Likes på Mikes første innlegg
    (2, 4),
    (3, 4),
    (5, 4),
    (7, 4),
    -- Likes på Sarahs første innlegg
    (1, 5),
    (3, 5),
    (6, 5),
    (9, 5),
    -- Likes på Alex' første innlegg
    (2, 6),
    (4, 6),
    (7, 6),
    (10, 6),
    -- Likes på Emilys første innlegg
    (1, 7),
    (3, 7),
    (5, 7),
    (8, 7),
    -- Likes på Davids første innlegg
    (2, 8),
    (4, 8),
    (6, 8),
    (9, 8),
    -- Likes på Olivias første innlegg
    (1, 9),
    (3, 9),
    (5, 9),
    (7, 9),
    -- Likes på Williams første innlegg
    (2, 10),
    (4, 10),
    (6, 10),
    (8, 10),
    -- Likes på Sophias første innlegg
    (6, 11),
    (7, 11),
    (8, 11),
    (9, 11),
    -- Likes på Johns andre innlegg
    (5, 12),
    (7, 12),
    (9, 12),
    (10, 12),
    -- Likes på Janes andre innlegg
    (1, 13),
    (4, 13),
    (7, 13),
    (10, 13),
    -- Likes på Mikes andre innlegg
    (2, 14),
    (5, 14),
    (8, 14),
    (9, 14),
    -- Likes på Sarahs andre innlegg
    (1, 15),
    (3, 15),
    (6, 15),
    (8, 15);
-- Likes på Alex' andre innlegg