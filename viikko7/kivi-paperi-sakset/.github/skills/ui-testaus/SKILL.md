---
name: ui-testaus
description: 'Testaa Kivi, paperi, sakset -sovelluksen web-käyttöliittymä selaimella Playwright MCP:n avulla. Käytä tätä taitoa, kun käyttöliittymää on muutettu tai kun käyttäjä pyytää testaamaan sitä.'
---

# Kivi, paperi, sakset -käyttöliittymän testaus

Testaa sovelluksen käyttöliittymä selaimella Playwright MCP:n avulla.

## Käynnistä sovellus

1. Tarkista projektin README-tiedostosta, miten web-sovellus käynnistetään.
2. Jos sovellus ei ole jo käynnissä, käynnistä se README:n ohjeen mukaan. Älä käynnistä toista palvelinta, jos sovellus on jo käynnissä.
3. Avaa selaimessa osoite `http://127.0.0.1:8000`.
4. Jos Playwright MCP:n selaintyökalut eivät ole käytettävissä tai sovellusta ei saada avattua, kerro siitä käyttäjälle. Älä väitä testausta tehdyksi.

## Testaa kaikki pelimuodot

Pelaa selaimessa yksi kokonainen ottelu jokaisessa pelimuodossa:

- Kaksinpeli
- Tekoäly
- Parannettu tekoäly

Aloita jokainen ottelu erikseen. Käytä käyttöliittymän painikkeita ja muita näkyviä toimintoja.

Tarkista jokaisessa pelimuodossa, että:

- pelaaja voi tehdä siirron
- käyttöliittymä näyttää siirron tuloksen oikein
- kierros ja pisteet päivittyvät oikein
- ottelu päättyy sovelluksen ilmoittamalla voittajalla
- ottelun päätyttyä uusi kierros ei ala vahingossa

Kaksinpelissä tarkista, että pelaajat voivat tehdä siirtonsa vuorotellen.

Tekoälypelissä tarkista, että tekoälyn siirto ja kierroksen tulos näkyvät käyttöliittymässä.

Parannetun tekoälyn pelissä tarkista lisäksi, että tasapeli käsitellään erillisenä tuloksena eikä sitä lasketa kummankaan pelaajan voitoksi. Jatka ottelua, kunnes käyttöliittymä ilmoittaa ottelun päättyneen.

Älä oleta tiettyä voittajaa tai lopputulosta. Tekoälyn siirrot voivat vaihdella.

## Tarkista virheellinen syöte

Jos käyttöliittymässä voi antaa syötteen tekstinä, kokeile myös virheellistä syötettä. Tarkista, että sovellus näyttää ymmärrettävän virheilmoituksen eikä päivitä pisteitä tai kierrosta virheellisen syötteen vuoksi.

Jos käyttöliittymässä ei ole tekstisyötettä tai muuta tapaa antaa virheellistä syötettä, kerro se raportissa. Älä muuta sovellusta testin suorittamiseksi.

## Tarkista virheet ja raportoi tulokset

Seuraa selaimen toimintaa ja tarkista Playwrightin konsoliviestit. Erota käyttöliittymän toimintaa estävät virheet harmittomista viesteistä. Esimerkiksi puuttuvan favicon-kuvakkeen 404-virhe ei yksinään tarkoita, että peli ei toimi.

Raportoi jokaisesta testatusta pelimuodosta:

- pelimuoto
- mitä testasit
- ottelun lopputulos
- toimiko käyttöliittymä odotetusti
- havaitut virheet ja niiden vaikutus

Kerro myös, jos testaus jäi kesken tai jokin kohta jäi tarkistamatta. Älä muuta projektin tiedostoja testauksen aikana.