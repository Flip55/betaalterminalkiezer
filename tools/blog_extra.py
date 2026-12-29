"""Questions and related articles per blog article, keyed by slug.

FAQ: three questions with a short answer. They are shown under the article and
in the FAQPage structured data. The questions were written from the keyword
list, not taken from a keyword tool; replace them when you have real search
questions. Every figure in an answer also appears in the article or on the
provider's page.

RELATED: three other articles to link to under "Lees ook".
"""

FIRST_BATCH = "2026-11-23"   # publication date of the first ten articles
SECOND_BATCH = "2026-12-29"  # publication date of the later articles
MODIFIED = "2026-12-29"

OLD = {"wat-kost-een-betaalterminal", "vast-bedrag-of-percentage", "betaalterminal-huren-of-kopen",
       "terminal-smartphone-of-qr-code", "online-betalingen-wat-kost-het", "elektronisch-betalen-verplicht",
       "overstappen-naar-andere-aanbieder", "kassa-en-betaalterminal-koppelen", "geregistreerde-kassa-horeca",
       "offertes-vergelijken-checklist"}

FAQ = {
    "betaalterminal-vergelijken": [
        ("Wat is de beste betaalterminal in België?", "Die bestaat niet voor iedereen. Welke terminal het goedkoopst is, hangt af van je kaartomzet en je gemiddelde ticket. Reken daarom elke aanbieder om naar één bedrag per maand."),
        ("Welke cijfers heb ik nodig om betaalterminals te vergelijken?", "Twee: hoeveel je per maand met de kaart ontvangt en hoeveel een klant gemiddeld betaalt. Daarmee ken je je aantal betalingen en kan je de kosten per aanbieder uitrekenen."),
        ("Waar moet ik naast de prijs op letten?", "Op de looptijd van het contract, hoe snel het geld op je rekening staat, wie je helpt bij een defect en of de terminal met je kassa werkt."),
    ],
    "betaalterminal-zonder-abonnement": [
        ("Bestaat er een betaalterminal zonder maandelijkse kosten?", "Ja. Bij SumUp (1,69% per betaling), myPOS One (1,49%) en Mollie Pay as you go (1,50% voor Bancontact) betaal je geen abonnement. Je koopt het toestel en betaalt per betaling."),
        ("Vanaf welke omzet loont een abonnement?", "Bij SumUp vanaf ongeveer 2.700 euro kaartomzet per maand, bij myPOS vanaf ongeveer 3.800 euro. Daaronder is de formule zonder abonnement goedkoper."),
        ("Bestaat er een betaalterminal zonder transactiekosten?", "Niet echt. Wel bestaan er formules met een aantal betalingen in een vast maandbedrag, en CCV rekent de eerste 1.000 Bancontact-betalingen tot 5 euro per maand niet aan."),
    ],
    "bancontact-terminal-kosten": [
        ("Hoeveel kost een Bancontact-betaling voor een handelaar?", "Dat verschilt per aanbieder: een vast bedrag van 0,075 tot 0,24 euro, of een percentage van 0,99% tot 1,69% van het bedrag. Met een QR-code van Bancontact Pro is het 0,06 euro."),
        ("Is een vast bedrag of een percentage goedkoper?", "Bij kleine bedragen een percentage, bij grotere bedragen een vast bedrag. Bij 0,13 euro tegenover 1,69% ligt het kantelpunt rond 7,70 euro."),
        ("Mag ik de kost van een Bancontact-betaling aanrekenen aan mijn klant?", "Nee. Reken de transactiekosten mee in je prijzen."),
    ],
    "kaartlezer-betaalterminal-betaalautomaat": [
        ("Wat is het verschil tussen een kaartlezer en een betaalterminal?", "Een betaalterminal werkt zelfstandig. Met een kaartlezer bedoelt men meestal een klein, goedkoop toestel dat samenwerkt met een app op je smartphone."),
        ("Wat kost een kaartlezer?", "De SumUp Solo Lite kost 34 euro zonder btw. Daarna betaal je een percentage per betaling."),
        ("Is een pinautomaat hetzelfde als een betaalterminal?", "Pinapparaat en pinautomaat zijn Nederlandse woorden. In Nederland is een pinapparaat een betaalterminal en een pinautomaat een geldautomaat."),
    ],
    "mobiele-betaalterminal": [
        ("Wat kost een mobiele betaalterminal per maand?", "In huur ongeveer 29 tot 38 euro per maand: 29,35 euro voor de CCV Compact A77, 36 euro voor de Worldline Saturn 1000F2 en 38,35 euro voor de CCV Plus Mobile A960. Daar komen de kosten per betaling bij."),
        ("Heeft een mobiele betaalterminal wifi of een simkaart nodig?", "Een van de twee. In je zaak volstaat wifi. Onderweg heb je een simkaart nodig. Bij de Saturn van Worldline zitten simkaart en mobiele data in de huur."),
        ("Kan ik een mobiele betaalterminal kopen in plaats van huren?", "Ja. Een kaartlezer van SumUp koop je vanaf 34 euro, de Saturn 1000F2 van Worldline kost 649 euro zonder btw."),
    ],
    "ccv-betaalterminal-prijzen": [
        ("Wat kost een betaalterminal van CCV per maand?", "De huur begint bij 29,35 euro per maand voor de mobiele Compact A77 en bij 42,85 euro voor de vaste Duo-Base. Daar komen eenmalige kosten en de kosten per betaling bij."),
        ("Hoeveel kost een Bancontact-betaling bij CCV?", "Tussen 0,240 euro en 0,075 euro, naargelang je aantal betalingen per maand. De eerste 1.000 Bancontact-betalingen tot 5 euro per maand zijn gratis."),
        ("Hoe lang loopt een huurcontract bij CCV?", "Twaalf maanden. Opzeggen kan tot drie maanden voor het einde; daarna loopt het contract door met een opzegtermijn van drie maanden."),
    ],
    "sumup-abonnement-en-alternatieven": [
        ("Wat kost het abonnement van SumUp?", "Betalingen Plus kost 19 euro per maand en verlaagt het tarief voor kaarten van particulieren van 1,69% naar 0,99%."),
        ("Vanaf wanneer loont het abonnement van SumUp?", "Vanaf ongeveer 2.700 euro kaartomzet per maand. SumUp zelf raadt het aan vanaf 2.900 euro."),
        ("Wat zijn alternatieven voor SumUp?", "Aanbieders met een vergelijkbaar model zijn myPOS en Mollie. Viva.com en Worldline Tap on Mobile rekenen een vast bedrag per Bancontact-betaling."),
    ],
    "debetkaart-of-kredietkaart-kosten-handelaar": [
        ("Wat is een debetkaart?", "Een kaart waarbij het bedrag meteen van de zichtrekening gaat. Bancontact, Maestro, Debit Mastercard, V Pay en Visa Debit zijn debetkaarten."),
        ("Waarom kost een kredietkaart een handelaar meer?", "Aanbieders rekenen voor kredietkaarten een percentage van het bedrag, soms met een vast bedrag erbij. Bij Worldline is dat 1,40% + 0,10 euro, tegenover 0,13 euro voor een Belgische debetkaart."),
        ("Kosten zakelijke en buitenlandse kaarten meer?", "Ja. Worldline rekent er 1,20% extra voor. Bij myPOS One kosten zulke kaarten 2,69% in plaats van 1,49%."),
    ],
    "betalingen-ontvangen-met-je-gsm": [
        ("Kan ik betalingen ontvangen met mijn gsm?", "Ja. Met een app van een betaalaanbieder houdt je klant zijn kaart of telefoon tegen jouw smartphone. Je hebt een toestel met NFC nodig."),
        ("Wat kost Tap to Pay voor een handelaar?", "Bij Worldline Tap on Mobile betaal je geen maandelijkse kost en 0,13 euro per Belgische debetbetaling. Bij myPOS geldt het tarief van je formule, vanaf 1,49% zonder maandelijkse kost."),
        ("Wat zijn de nadelen van betalen via je smartphone?", "Alleen contactloze betalingen zijn mogelijk, er is geen papieren bonnetje en je telefoon moet opgeladen bij de hand zijn."),
    ],
    "payconiq-voor-handelaars": [
        ("Wat kost Payconiq voor handelaars?", "De dienst heet bij de banken vandaag Bancontact Pro. Ze kost 0,06 euro per betaling in je zaak en 18 euro per jaar, zonder btw."),
        ("Heb ik een toestel nodig voor betalingen met een QR-code?", "Nee. Je gebruikt een QR-sticker of maakt een QR-code aan op je smartphone, tablet, pc of kassa."),
        ("Kan een klant met een bankkaart betalen via de QR-code?", "Nee. De klant betaalt met de app Bancontact Pay of met de app van zijn bank. Kaarten aanvaard je er niet mee."),
    ],
    "webshop-starten-betaalmethoden": [
        ("Welke betaalmethoden heeft een Belgische webshop nodig?", "Minstens Bancontact, en daarnaast Visa en Mastercard voor wie met een kredietkaart of vanuit het buitenland betaalt."),
        ("Wat kost een online Bancontact-betaling?", "Bij de aanbieders met een publiek tarief tussen 0,35 en 0,39 euro per betaling: 0,35 euro bij Stripe, 0,37 euro bij Viva.com en 0,39 euro bij Mollie."),
        ("Wat is een betaalprovider?", "Een bedrijf dat de betalingen van je klanten verwerkt en het geld op je rekening zet. Je koppelt het aan je webshop, meestal met een plug-in."),
    ],
    "kassasysteem-huren-of-kopen": [
        ("Wat kost een kassasysteem per maand?", "Bij leveranciers met publieke prijzen: software vanaf 89 euro per maand bij Lightspeed Restaurant, en een volledig pakket in huur vanaf 139 euro per maand bij Caresta."),
        ("Is een kassa huren of kopen voordeliger?", "Huren houdt je startkost laag en bevat meestal ondersteuning. Kopen is op lange termijn vaak goedkoper, maar updates en herstellingen zijn dan voor jou."),
        ("Heb ik in de horeca een geregistreerde kassa nodig?", "Als je maaltijden serveert en boven een bepaalde omzet komt, wel. Vraag je boekhouder of de FOD Financiën of de regel voor jouw zaak geldt."),
    ],
    "wat-kost-een-betaalterminal": [
        ("Wat kost een betaalterminal per maand?", "Dat hangt af van je omzet. Voor een winkel met 7.500 euro kaartomzet en een gemiddeld ticket van 22 euro komen de publieke tarieven uit tussen ongeveer 61 en 95 euro per maand."),
        ("Uit welke kosten bestaat de factuur van een betaalterminal?", "Uit drie delen: het toestel (huur of aankoop), de vaste kosten per maand en de kosten per betaling."),
        ("Wat kost het huren van een betaalterminal?", "Bij de klassieke aanbieders ongeveer 30 tot 45 euro per maand, bijvoorbeeld 29,35 euro voor de CCV Compact A77 en 36 euro voor de Worldline Saturn 1000F2."),
    ],
    "vast-bedrag-of-percentage": [
        ("Wanneer is een vast bedrag per betaling goedkoper dan een percentage?", "Zodra je klant meer betaalt dan het vaste bedrag gedeeld door het percentage. Bij 0,13 euro tegenover 1,69% is dat ongeveer 7,70 euro."),
        ("Welke aanbieders rekenen een vast bedrag per Bancontact-betaling?", "Onder meer Worldline (0,13 euro), Viva.com (0,14 euro), myPOS in de formule Pro (0,12 euro) en CCV (0,075 tot 0,240 euro)."),
        ("Zijn kleine Bancontact-betalingen ergens gratis?", "Bij CCV zijn de eerste 1.000 Bancontact-betalingen tot 5 euro per maand gratis."),
    ],
    "betaalterminal-huren-of-kopen": [
        ("Is een betaalterminal huren of kopen goedkoper?", "Kopen is na een tijd goedkoper. Bij de Saturn 1000F2 van Worldline (649 euro aankoop of 36 euro huur per maand) verdien je de aankoop met een servicecontract erbij na ongeveer 32 maanden terug."),
        ("Wat zit er in de huurprijs van een betaalterminal?", "Bij Worldline zitten service, een simkaart met mobiele data en een vervangtoestel binnen één werkdag in de huur."),
        ("Hoe lang zit ik vast aan een huurcontract?", "Dat verschilt per aanbieder. Bij CCV loopt een huurcontract 12 maanden."),
    ],
    "terminal-smartphone-of-qr-code": [
        ("Heb ik een betaalterminal nodig om elektronisch betaald te worden?", "Nee. Je kan ook een app op je smartphone gebruiken of een QR-code die je klant met zijn bankapp scant."),
        ("Wat is de goedkoopste manier om elektronische betalingen aan te nemen?", "Per betaling is dat de QR-code van Bancontact Pro: 0,06 euro per betaling en 18 euro per jaar. Je aanvaardt er wel geen kaarten mee."),
        ("Kan ik een terminal en een QR-code combineren?", "Ja. Veel zaken hangen een QR-sticker naast hun terminal. Elke klant die scant, kost dan minder."),
    ],
    "online-betalingen-wat-kost-het": [
        ("Wat kost een online betaling in een webshop?", "Meestal een vast bedrag, een percentage of beide. Voor Bancontact vragen Stripe, Viva.com en Mollie 0,35 tot 0,39 euro; voor Visa en Mastercard 1,5% tot 2,19% plus ongeveer 0,25 euro."),
        ("Waarom weegt het vaste bedrag zwaar bij kleine bestellingen?", "Omdat het niet meeschaalt. 0,37 euro is 3,7% van een bestelling van 10 euro, maar 0,37% van een bestelling van 100 euro."),
        ("Kan ik online alleen Bancontact aanbieden?", "Ja, bijvoorbeeld met Bancontact Pro. Je aanvaardt dan geen kredietkaarten."),
    ],
    "elektronisch-betalen-verplicht": [
        ("Is een betaalterminal verplicht in België?", "Een terminal niet, een elektronisch betaalmiddel wel. Een QR-code of een betaalapp telt ook."),
        ("Mag ik nog cash aannemen?", "Ja. De regel zegt dat je daarnaast minstens één elektronisch betaalmiddel aanbiedt."),
        ("Wat is de goedkoopste manier om aan de verplichting te voldoen?", "Een QR-code zonder toestel of een kaartlezer zonder abonnement. Je betaalt dan alleen als je een betaling ontvangt, plus een kleine vaste kost."),
    ],
    "overstappen-naar-andere-aanbieder": [
        ("Kan ik zomaar van terminalaanbieder veranderen?", "Ja, als je de opzegtermijn van je contract respecteert. Bij aanbieders zonder contract stop je wanneer je wil."),
        ("Wat is de opzegtermijn van een huurcontract?", "Dat staat in je contract. Bij CCV kan je een huurcontract van 12 maanden tot drie maanden voor het einde opzeggen."),
        ("Hoe voorkom ik dat ik zonder terminal zit?", "Bestel de nieuwe terminal voor je de oude opzegt en test hem een week naast de oude."),
    ],
    "kassa-en-betaalterminal-koppelen": [
        ("Wat is een kassakoppeling?", "Een verbinding waarbij de kassa het bedrag zelf naar de terminal stuurt en meteen weet dat de betaling gelukt is."),
        ("Werkt elke betaalterminal met elke kassa?", "Nee. Vraag je kassaleverancier welke terminals hij ondersteunt voor je een terminal bestelt."),
        ("Kost een kassakoppeling extra?", "Soms, eenmalig of per maand. Vraag het na bij de kassaleverancier en bij de aanbieder van de terminal."),
    ],
    "geregistreerde-kassa-horeca": [
        ("Wat is een geregistreerde kassa?", "Een kassasysteem dat elke verkoop vastlegt in een aparte module, de blackbox, zodat de gegevens achteraf niet gewijzigd kunnen worden."),
        ("Wanneer is een geregistreerde kassa verplicht?", "Voor zaken die maaltijden serveren, vanaf een bepaalde omzet. Volgens Bobex ligt die grens op 25.000 euro per jaar uit maaltijden, zonder btw. Vraag je boekhouder of de regel voor jou geldt."),
        ("Wat vraag ik aan een kassaleverancier?", "Of het systeem erkend is, of de blackbox in de prijs zit, wie de installatie doet en met welke betaalterminals het werkt."),
    ],
    "offertes-vergelijken-checklist": [
        ("Hoe vergelijk ik twee offertes voor een betaalterminal?", "Reken elke offerte om naar één bedrag per maand: de vaste kosten plus de kosten per betaling met je eigen omzet en gemiddelde ticket."),
        ("Welke kosten worden in offertes vaak vergeten?", "Jaarlijkse bijdragen, installatie- of leveringskosten en het hogere tarief voor zakelijke kaarten en kaarten van buiten Europa."),
        ("Zijn de prijzen in een offerte met of zonder btw?", "Meestal zonder btw, maar dat staat er niet altijd bij. Vraag het na."),
    ],
}

RELATED = {
    "betaalterminal-vergelijken": ["wat-kost-een-betaalterminal", "offertes-vergelijken-checklist", "betaalterminal-zonder-abonnement"],
    "betaalterminal-zonder-abonnement": ["sumup-abonnement-en-alternatieven", "vast-bedrag-of-percentage", "betalingen-ontvangen-met-je-gsm"],
    "bancontact-terminal-kosten": ["vast-bedrag-of-percentage", "debetkaart-of-kredietkaart-kosten-handelaar", "payconiq-voor-handelaars"],
    "kaartlezer-betaalterminal-betaalautomaat": ["mobiele-betaalterminal", "terminal-smartphone-of-qr-code", "betaalterminal-huren-of-kopen"],
    "mobiele-betaalterminal": ["kaartlezer-betaalterminal-betaalautomaat", "betalingen-ontvangen-met-je-gsm", "betaalterminal-huren-of-kopen"],
    "ccv-betaalterminal-prijzen": ["bancontact-terminal-kosten", "overstappen-naar-andere-aanbieder", "betaalterminal-vergelijken"],
    "sumup-abonnement-en-alternatieven": ["betaalterminal-zonder-abonnement", "vast-bedrag-of-percentage", "kaartlezer-betaalterminal-betaalautomaat"],
    "debetkaart-of-kredietkaart-kosten-handelaar": ["bancontact-terminal-kosten", "wat-kost-een-betaalterminal", "elektronisch-betalen-verplicht"],
    "betalingen-ontvangen-met-je-gsm": ["payconiq-voor-handelaars", "terminal-smartphone-of-qr-code", "betaalterminal-zonder-abonnement"],
    "payconiq-voor-handelaars": ["betalingen-ontvangen-met-je-gsm", "terminal-smartphone-of-qr-code", "bancontact-terminal-kosten"],
    "webshop-starten-betaalmethoden": ["online-betalingen-wat-kost-het", "payconiq-voor-handelaars", "debetkaart-of-kredietkaart-kosten-handelaar"],
    "kassasysteem-huren-of-kopen": ["kassa-en-betaalterminal-koppelen", "geregistreerde-kassa-horeca", "betaalterminal-huren-of-kopen"],
    "wat-kost-een-betaalterminal": ["betaalterminal-vergelijken", "vast-bedrag-of-percentage", "betaalterminal-huren-of-kopen"],
    "vast-bedrag-of-percentage": ["bancontact-terminal-kosten", "wat-kost-een-betaalterminal", "betaalterminal-zonder-abonnement"],
    "betaalterminal-huren-of-kopen": ["mobiele-betaalterminal", "wat-kost-een-betaalterminal", "overstappen-naar-andere-aanbieder"],
    "terminal-smartphone-of-qr-code": ["betalingen-ontvangen-met-je-gsm", "payconiq-voor-handelaars", "kaartlezer-betaalterminal-betaalautomaat"],
    "online-betalingen-wat-kost-het": ["webshop-starten-betaalmethoden", "payconiq-voor-handelaars", "vast-bedrag-of-percentage"],
    "elektronisch-betalen-verplicht": ["terminal-smartphone-of-qr-code", "betaalterminal-zonder-abonnement", "payconiq-voor-handelaars"],
    "overstappen-naar-andere-aanbieder": ["offertes-vergelijken-checklist", "betaalterminal-vergelijken", "ccv-betaalterminal-prijzen"],
    "kassa-en-betaalterminal-koppelen": ["kassasysteem-huren-of-kopen", "geregistreerde-kassa-horeca", "mobiele-betaalterminal"],
    "geregistreerde-kassa-horeca": ["kassasysteem-huren-of-kopen", "kassa-en-betaalterminal-koppelen", "elektronisch-betalen-verplicht"],
    "offertes-vergelijken-checklist": ["betaalterminal-vergelijken", "wat-kost-een-betaalterminal", "overstappen-naar-andere-aanbieder"],
}

# Extra links under "Lees ook": (label, path from the blog folder)
EXTRA_LINKS = {
    "ccv-betaalterminal-prijzen": [("CCV: tarieven en onze berekening", "../aanbieders/ccv.html"), ("Worldline vs CCV", "../vergelijk/worldline-vs-ccv.html")],
    "sumup-abonnement-en-alternatieven": [("SumUp vs myPOS", "../vergelijk/sumup-vs-mypos.html"), ("SumUp: tarieven en onze berekening", "../aanbieders/sumup.html")],
    "webshop-starten-betaalmethoden": [("Mollie vs Stripe", "../vergelijk/mollie-vs-stripe.html")],
    "online-betalingen-wat-kost-het": [("Mollie vs Stripe", "../vergelijk/mollie-vs-stripe.html")],
    "payconiq-voor-handelaars": [("Bancontact Pro: tarieven en onze berekening", "../aanbieders/bancontact-pro.html")],
    "geregistreerde-kassa-horeca": [("Betaalterminal voor horeca", "../sectoren/horeca.html")],
    "mobiele-betaalterminal": [("Betaalterminal voor je foodtruck of marktkraam", "../sectoren/foodtruck.html")],
    "betaalterminal-vergelijken": [("Worldline vs CCV", "../vergelijk/worldline-vs-ccv.html"), ("SumUp vs myPOS", "../vergelijk/sumup-vs-mypos.html")],
    "betaalterminal-zonder-abonnement": [("Betaaloplossing voor een vzw of vereniging", "../sectoren/vzw.html")],
}
