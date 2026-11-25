# Oppdrag 1 utvidet

Brukeren skal kunne bestille biletter for en film så man trenger å vite navnet til kunden, emailen til kunden, hvilen film de skal se antall barenbilleter, antall voksenbiletter og når bestillingen ble gjort.


-kunder:
kude_id AUTO_INCREMENT (PK)
navn 
email

-filmer:
film_id AUTO_INCREMENT (PK)
navn 
voksenpris
barnepris

-bestillinger:
kunde_id (FK)
film_id (FK)
dato
voksne
barn
