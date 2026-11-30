# Konstruktionslabbet – koncept

**Mål (en sak per app):** eleven ska förstå varför en konstruktion håller: att trianglar gör en ram
styv, att en del av en bärande konstruktion sträcks (drag) medan en annan pressas ihop (tryck), och
att materialens elasticitet och hållfasthet avgör vad de kan användas till.

**Målgrupp:** teknik åk 7–9. Även åk 4–6 som introduktion.

**Kärnmekanik (touch först):** en ritning och två–tre stora svarskort. Ett tryck per uppgift.
Inget drag, ingen tid, inga liv. Efter svaret ritas det valda alternativet in i scenen: ramen viker
sig eller står kvar, rätt del ringas in, materialet byts ut.

**5-minuterssession:** nio uppgifter i tre nivåer (3 + 3 + 3) och en stjärna per rätt svar på första
försöket. Hela rundan tar 3–6 minuter och kan spelas om direkt.

**Belöning barnet kan berätta om:** "Jag byggde en bro som höll – krysset gör fyra trianglar, så
ramen kan inte vrida sig."

**Vad eleven lär:** snedstag och triangulering, drag- och tryckkrafter i samma konstruktion (pelare,
vajer, över- och underkant i fackverk), samt materialval utifrån dragstyrka, elasticitet och sprödhet.

**Lgr22:** TK.7-9.2.3 – "Tekniska lösningar för hållfasta och stabila konstruktioner samt betydelsen
av materialens egenskaper, till exempel drag- och tryckhållfasthet, hårdhet och elasticitet."

**Varför iPad:** allt ryms på en skärm i både liggande och stående, svarskorten är 115–147 px höga,
ritningen ritas om direkt vid tryck, frågan både skrivs och läses upp (klassrummet är ofta tyst),
och det finns en synlig ljudknapp.

## Testplan (mätbara krav)

1. `node verify.cjs` – 9 uppgifter, 3 per nivå, rätt svar mot handskriven facitnyckel, alla meningar
   har mp3, Lgr22-citatet ordagrant i index.html. Krav: 0 fel.
2. Layout utan sidoscroll i 1024×768, 768×1024, 390×844 och 1440×900:
   `scrollHeight-innerHeight == 0` och `scrollWidth-innerWidth == 0`, både före och efter svar.
3. Spela hela rundan med riktiga touch-händelser: 9/9 stjärnor, nivåövergångar, "Alla nivåer klara".
4. Felvägen: fel svar ger 0 stjärnor, rätt kort markeras grönt, förklaringen skrivs ut.
5. Ingen inloggning, inga länkar ut, ingen reklam, ingen tredjepartsförfrågan utom kodsnutten.

## Resultat

- verify.cjs: 9 uppgifter, 32 meningar, 32 röstfiler, 0 fel.
- Layout: 0 px scroll i alla fyra storlekar, både före och efter svar.
- Hela rundan spelad med touch: 9/9 stjärnor, tre nivåskärmar i rätt ordning.
- Felvägen prövad: 0 stjärnor, `felsvar` + `rattsvar`-markering, förklaring synlig.