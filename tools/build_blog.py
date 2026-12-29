#!/usr/bin/env python3
"""Builds the static blog: blog/index.html and one page per article.

Run from the repository root:  python3 tools/build_blog.py
Add an article by appending to ARTICLES and running the script again.

The articles are test content. Prices in them come from the providers' own
sites (see assets/quiz-config.js for the sources) and were checked on CHECKED.
"""
import html
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from blog_extra import EXTRA_LINKS, FAQ, FIRST_BATCH, MODIFIED, OLD, RELATED, SECOND_BATCH
from layout import BRAND, CHECKED, CTA_LABEL, ORG, SITE, breadcrumbs, faq_html, faq_ld, foot, head  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "blog"
DATE = CHECKED
SRC = (f'<p class="source">Prijzen van de sites van de aanbieders, nagekeken op {CHECKED}. '
       'Ze kunnen intussen gewijzigd zijn. De bronnen staan bij elke aanbieder op de overzichtspagina\'s '
       'voor <a href="../betaalterminals.html">betaalterminals</a>, <a href="../smartphone-en-qr.html">smartphone en QR</a> '
       'en <a href="../online-betalen.html">online betalen</a>.</p>')

# Themes on the blog overview, in this order.
CATS = [
    ("kosten", "Kosten en vergelijken"),
    ("zaak", "Betaalterminals"),
    ("zonder", "Smartphone en QR-code"),
    ("online", "Online betalen"),
    ("kassa", "Kassa en regels"),
]

# "kw" holds the search terms an article is written for (from the keyword research). It is not printed.
ARTICLES = [
    {
        "slug": "betaalterminal-vergelijken",
        "cat": "kosten", "kw": "betaalterminal vergelijken, beste betaalterminal belgie",
        "title": "Betaalterminal vergelijken: zo vind je de beste voor jouw zaak",
        "summary": "De beste betaalterminal bestaat niet. Welke het goedkoopst is, hangt af van je omzet en je gemiddelde ticket. Zo vergelijk je in vier stappen.",
        "body": f"""
<p>Wie betaalterminals wil vergelijken, botst snel op een probleem: elke aanbieder rekent anders. De ene vraagt huur en een vast bedrag per betaling, de andere niets per maand en een percentage. Een lijst met "de beste betaalterminal van België" helpt je daarom weinig. Je eigen cijfers wel.</p>
<h2>Stap 1: ken je twee cijfers</h2>
<p>Je hebt maar twee getallen nodig: hoeveel je per maand met de kaart ontvangt en wat een klant gemiddeld betaalt. Deel het eerste door het tweede en je kent je aantal betalingen.</p>
<h2>Stap 2: reken alles om naar één bedrag per maand</h2>
<p>Tel per aanbieder de vaste kosten en de kosten per betaling op. Voor een winkel met 7.500 euro kaartomzet en een gemiddeld ticket van 22 euro geeft dat met de publieke tarieven:</p>
<table>
<tr><th>Aanbieder en formule</th><th>Geschat per maand</th></tr>
<tr><td>Viva.com, Default-pakket</td><td>€ 60,65</td></tr>
<tr><td>CCV, Compact A77 in huur</td><td>€ 81,71</td></tr>
<tr><td>myPOS, Pro</td><td>€ 82,52</td></tr>
<tr><td>SumUp, Betalingen Plus</td><td>€ 93,25</td></tr>
<tr><td>Mollie, Pro</td><td>€ 94,20</td></tr>
<tr><td>Worldline, Saturn 1000F2 in huur</td><td>€ 94,81</td></tr>
</table>
<p>Bij Viva.com staat de prijs van het toestel niet op de tarievenpagina. Die komt er dus nog bij.</p>
<h2>Stap 3: kijk wat er verandert bij andere cijfers</h2>
<p>Dezelfde aanbieders, maar met een gemiddeld ticket van 4 euro: dan wordt CCV met ongeveer 52 euro per maand de goedkoopste, omdat de eerste 1.000 kleine Bancontact-betalingen er gratis zijn. Bij een startende zaak met 1.500 euro kaartomzet winnen de formules zonder huur. De volgorde is dus voor elke zaak anders.</p>
<h2>Stap 4: vergelijk ook wat geen geld is</h2>
<ul>
<li>Hoe lang loopt het contract en hoe zeg je op?</li>
<li>Hoe snel staat het geld op je rekening?</li>
<li>Wie helpt je als het toestel uitvalt, en wanneer?</li>
<li>Werkt de terminal met je kassa?</li>
</ul>
<p>De rekentool doet stap 1 tot 3 voor jou en toont bij elk bedrag de berekening.</p>
{SRC}
""",
    },
    {
        "slug": "betaalterminal-zonder-abonnement",
        "cat": "kosten", "kw": "betaalterminal zonder abonnement, goedkoopste betaalterminal, prijs betaalterminal, betaalterminal zonder transactiekosten",
        "title": "Betaalterminal zonder abonnement: de goedkoopste keuze?",
        "summary": "Geen huur en geen maandelijkse kost klinkt het goedkoopst. Dat klopt tot een bepaalde omzet. Daarboven betaal je meer dan met een abonnement.",
        "body": f"""
<p>Een betaalterminal zonder abonnement betaal je één keer. Daarna kost hij alleen iets als je een betaling ontvangt. Voor starters en kleine zaken is dat vaak de goedkoopste oplossing.</p>
<h2>Welke oplossingen hebben geen maandelijkse kost?</h2>
<ul>
<li><strong>SumUp, Betaal naar gebruik:</strong> 1,69% per betaling. De kaartlezer Solo Lite kost 34 euro zonder btw.</li>
<li><strong>myPOS One:</strong> 1,49% per betaling, geen maandelijkse kost.</li>
<li><strong>Mollie, Pay as you go:</strong> 1,50% voor Bancontact en 1,80% voor andere kaarten van particulieren. De Tap-terminal kost 95 euro.</li>
<li><strong>Worldline Tap on Mobile:</strong> een app op je Android-smartphone, zonder maandelijkse kost of activatiekost. 0,13 euro per Belgische debetbetaling.</li>
</ul>
<p>Viva.com heeft een Zero-pakket zonder maandprijs, maar met een minimumbedrag van 4,99 euro per maand.</p>
<h2>Wat kost dat per maand?</h2>
<p>Voor een starter met 1.500 euro kaartomzet en een gemiddeld ticket van 22 euro:</p>
<table>
<tr><th>Aanbieder en formule</th><th>Geschat per maand</th></tr>
<tr><td>Viva.com, Default-pakket</td><td>€ 16,07</td></tr>
<tr><td>myPOS One</td><td>€ 22,35</td></tr>
<tr><td>Mollie, Pay as you go</td><td>€ 22,95</td></tr>
<tr><td>SumUp, Betaal naar gebruik</td><td>€ 25,35</td></tr>
<tr><td>CCV, Compact A77 in huur</td><td>€ 45,87</td></tr>
<tr><td>Worldline, Saturn 1000F2 in huur</td><td>€ 51,73</td></tr>
</table>
<p>Bij weinig omzet zijn de formules zonder huur duidelijk goedkoper. Bij 7.500 euro omzet schuiven de formules met een vaste kost naar voren, omdat een percentage dan zwaarder doorweegt.</p>
<h2>Wanneer loont een abonnement toch?</h2>
<p>Deel de prijs van het abonnement door het verschil in percentage. Bij SumUp verlaagt Betalingen Plus (19 euro per maand) het tarief van 1,69% naar 0,99%: dat loont vanaf ongeveer 2.700 euro kaartomzet per maand. Bij myPOS (van 1,49% naar 0,99% voor 19 euro) ligt het punt op 3.800 euro.</p>
<h2>Bestaat een betaalterminal zonder transactiekosten?</h2>
<p>Niet echt. Iemand betaalt de verwerking altijd. Wat wel bestaat: formules waarin een aantal betalingen in een vast maandbedrag zit, en uitzonderingen voor kleine bedragen. Zo rekent CCV de eerste 1.000 Bancontact-betalingen tot 5 euro per maand niet aan.</p>
{SRC}
""",
    },
    {
        "slug": "bancontact-terminal-kosten",
        "cat": "kosten", "kw": "bancontact terminal, terminal bancontact, bancontact betaalterminal, transactiekosten bancontact",
        "title": "Bancontact-terminal: wat kost een Bancontact-betaling per aanbieder?",
        "summary": "Van 6 cent tot 1,69% van het bedrag: de transactiekosten voor Bancontact lopen sterk uiteen. Een overzicht met de publieke tarieven.",
        "body": f"""
<p>De meeste betalingen in een Belgische zaak gebeuren met Bancontact. Wat één zo'n betaling kost, bepaalt dus het grootste deel van je factuur. Dit vragen de aanbieders die hun tarief publiceren.</p>
<table>
<tr><th>Aanbieder</th><th>Bancontact-betaling aan de terminal</th></tr>
<tr><td>Worldline</td><td>€ 0,13</td></tr>
<tr><td>Viva.com</td><td>€ 0,14</td></tr>
<tr><td>myPOS</td><td>1,49% (One), 0,99% (Plus) of € 0,12 (Pro)</td></tr>
<tr><td>CCV</td><td>€ 0,240 tot € 0,075, naargelang je aantal betalingen per maand</td></tr>
<tr><td>SumUp</td><td>1,69%, of 0,99% met Betalingen Plus (geen apart Bancontact-tarief vermeld)</td></tr>
<tr><td>Mollie</td><td>1,50% (Pay as you go) of € 0,15 + 0,20% (Pro)</td></tr>
<tr><td>Bancontact Pro, QR-code zonder terminal</td><td>€ 0,06</td></tr>
</table>
<h2>Wat betekent dat in centen?</h2>
<ul>
<li><strong>Een betaling van 10 euro:</strong> 13 cent bij een vast bedrag van 0,13 euro, 17 cent bij 1,69%.</li>
<li><strong>Een betaling van 50 euro:</strong> nog altijd 13 cent bij een vast bedrag, maar 85 cent bij 1,69%.</li>
<li><strong>Een betaling van 4 euro:</strong> 13 cent bij een vast bedrag, 7 cent bij 1,69% en gratis bij CCV voor de eerste 1.000 per maand.</li>
</ul>
<h2>De transactiekost is niet alles</h2>
<p>Een laag bedrag per betaling gaat vaak samen met huur of een abonnement. Worldline rekent 36 euro huur per maand en 60 euro per jaar; myPOS Pro kost 39 euro per maand. Pas als je alles optelt, weet je wie het goedkoopst is.</p>
<h2>Mag je de kost doorrekenen aan je klant?</h2>
<p>Nee. Reken de transactiekosten mee in je prijzen.</p>
{SRC}
""",
    },
    {
        "slug": "kaartlezer-betaalterminal-betaalautomaat",
        "cat": "zaak", "kw": "kaartlezer, betaalautomaat, pinautomaat, bancontact machine",
        "title": "Kaartlezer, betaalterminal of betaalautomaat: wat is het verschil?",
        "summary": "Kaartlezer, Bancontact-machine, betaalautomaat, pinautomaat: de woorden lopen door elkaar. Dit bedoelen aanbieders ermee.",
        "body": f"""
<p>Wie een toestel zoekt om kaartbetalingen aan te nemen, vindt een handvol woorden voor ongeveer hetzelfde. Het verschil zit in de grootte van het toestel en in wat het zelf kan.</p>
<h2>Betaalterminal</h2>
<p>Het gewone woord in België. Een toestel met scherm en toetsen (of een aanraakscherm) waar je klant zijn kaart of telefoon tegen houdt. Het werkt zelfstandig, via je internetkabel, wifi of een simkaart. Veel mensen zeggen ook Bancontact-machine of Bancontact-toestel.</p>
<h2>Kaartlezer</h2>
<p>Meestal bedoelt men een klein, goedkoop toestel dat samenwerkt met een app op je smartphone. De SumUp Solo Lite kost bijvoorbeeld 34 euro zonder btw. Je koopt het toestel en betaalt daarna een percentage per betaling. Handig voor starters, markten en wie bij de klant thuis werkt.</p>
<h2>Betaalautomaat</h2>
<p>Dit woord gebruiken sommigen voor een betaalterminal. Het kan ook een onbemand toestel zijn, zoals bij een parking of een drankautomaat. Vraag dus altijd na wat een aanbieder bedoelt.</p>
<h2>Pinautomaat en pinapparaat</h2>
<p>Nederlandse woorden. In Nederland is een pinapparaat een betaalterminal en een pinautomaat een geldautomaat. Kom je ze tegen op een site, kijk dan of de prijzen en voorwaarden wel voor België gelden.</p>
<h2>Welk toestel heb jij nodig?</h2>
<ul>
<li><strong>Vaste toonbank, veel betalingen:</strong> een vaste terminal, vaak in huur. Bij CCV vanaf 42,85 euro per maand.</li>
<li><strong>Aan tafel, op het terras of onderweg:</strong> een mobiele terminal. Bij CCV vanaf 29,35 euro per maand, bij Worldline 36 euro.</li>
<li><strong>Af en toe een betaling:</strong> een kaartlezer of een app op je smartphone.</li>
</ul>
{SRC}
""",
    },
    {
        "slug": "mobiele-betaalterminal",
        "cat": "zaak", "kw": "mobiele betaalterminal, draadloze betaalterminal, draagbare betaalterminal",
        "title": "Mobiele betaalterminal: prijzen en waar je op moet letten",
        "summary": "Een draadloze betaalterminal neem je mee naar de tafel, het terras of de klant. Dit kosten de bekendste toestellen.",
        "body": f"""
<p>Een mobiele of draagbare betaalterminal heeft een batterij en werkt via wifi of een simkaart. Je bent dus niet gebonden aan de toonbank.</p>
<h2>Wat kost een mobiele betaalterminal?</h2>
<table>
<tr><th>Toestel</th><th>Prijs</th></tr>
<tr><td>SumUp Solo Lite (werkt met je smartphone)</td><td>€ 34 aankoop</td></tr>
<tr><td>SumUp Solo met printer</td><td>€ 109 aankoop</td></tr>
<tr><td>SumUp Terminal</td><td>€ 169 aankoop</td></tr>
<tr><td>CCV Compact A77</td><td>€ 29,35 huur per maand</td></tr>
<tr><td>CCV Plus Mobile A960</td><td>€ 38,35 huur per maand</td></tr>
<tr><td>Worldline Saturn 1000F2</td><td>€ 36 huur per maand, of € 649 aankoop</td></tr>
</table>
<p>Prijzen zonder btw waar de aanbieder dat vermeldt. Bij de gehuurde toestellen komen nog eenmalige kosten en de kosten per betaling.</p>
<h2>Vijf vragen voor je kiest</h2>
<ol>
<li><strong>Welke verbinding?</strong> Wifi volstaat in je zaak. Op een markt of bij klanten thuis heb je een simkaart nodig. Bij de Saturn van Worldline zitten simkaart en mobiele data in de huur.</li>
<li><strong>Hoe lang gaat de batterij mee?</strong> Vraag of het toestel een volledige werkdag haalt.</li>
<li><strong>Heb je een bonnetje nodig?</strong> Niet elk toestel heeft een printer.</li>
<li><strong>Moet het met je kassa werken?</strong> Vraag het na vóór je bestelt.</li>
<li><strong>Wat als het stukgaat?</strong> Bij huur is vervanging meestal inbegrepen. Bij aankoop niet altijd.</li>
</ol>
<h2>Of helemaal zonder toestel?</h2>
<p>Voor wie weinig betalingen krijgt, kan een app op de smartphone of een QR-code volstaan. Lees daarover het artikel over betalingen ontvangen met je gsm.</p>
{SRC}
""",
    },
    {
        "slug": "ccv-betaalterminal-prijzen",
        "cat": "zaak", "kw": "ccv betaalterminal",
        "title": "CCV-betaalterminal: prijzen, transactiekosten en contract",
        "summary": "Wat kost een betaalterminal van CCV per maand? De huurprijzen, de staffel per betaling en de voorwaarden op een rij.",
        "body": f"""
<p>CCV is een van de bekende aanbieders van betaalterminals in België. De prijzen staan op de eigen site. Dit vonden we er.</p>
<h2>Huurprijzen</h2>
<table>
<tr><th>Toestel</th><th>Huur per maand</th><th>Eenmalig</th></tr>
<tr><td>CCV Compact A77 (mobiel)</td><td>€ 29,35</td><td>€ 69 + € 27,50</td></tr>
<tr><td>CCV Plus Mobile A960 (mobiel)</td><td>€ 38,35</td><td>€ 69 + € 27,50</td></tr>
<tr><td>CCV Duo-Base (vast)</td><td>vanaf € 42,85</td><td>€ 144 + € 27,50</td></tr>
</table>
<p>De 27,50 euro is een eenmalige stabiliteitstoeslag per toestel.</p>
<h2>Kosten per betaling</h2>
<p>Voor Bancontact en debetkaarten werkt CCV met een staffel: hoe meer betalingen per maand, hoe lager de prijs per stuk.</p>
<table>
<tr><th>Betalingen per maand</th><th>Prijs per betaling</th></tr>
<tr><td>1 tot 99</td><td>€ 0,240</td></tr>
<tr><td>100 tot 199</td><td>€ 0,188</td></tr>
<tr><td>200 tot 399</td><td>€ 0,140</td></tr>
<tr><td>400 tot 749</td><td>€ 0,116</td></tr>
<tr><td>750 tot 1.099</td><td>€ 0,100</td></tr>
<tr><td>1.100 tot 2.499</td><td>€ 0,082</td></tr>
<tr><td>vanaf 2.500</td><td>€ 0,075</td></tr>
</table>
<p>De eerste 1.000 Bancontact-betalingen tot 5 euro per maand zijn gratis; daarna kosten ze 0,02 euro. Kredietkaarten van Visa en Mastercard binnen Europa: vanaf 1,25%. Op de dag dat we de pagina nakeken, liep er ook een tijdelijke actie voor kleine Bancontact-betalingen tot 15 euro.</p>
<h2>Contract</h2>
<p>Een huurcontract loopt 12 maanden. Opzeggen kan tot drie maanden voor het einde. Doe je dat niet, dan loopt het contract door voor onbepaalde tijd, met een opzegtermijn van drie maanden.</p>
<h2>Voor wie is CCV voordelig?</h2>
<p>In onze berekening komt CCV vooral goed uit bij veel kleine betalingen. Een zaak met 7.500 euro kaartomzet en een gemiddeld ticket van 4 euro betaalt ongeveer 52 euro per maand, minder dan bij de andere aanbieders in de rekentool. Bij een ticket van 22 euro is dat ongeveer 82 euro.</p>
{SRC}
""",
    },
    {
        "slug": "sumup-abonnement-en-alternatieven",
        "cat": "zaak", "kw": "sumup abonnement, alternatief sumup",
        "title": "SumUp: met of zonder abonnement, en welke alternatieven zijn er?",
        "summary": "SumUp kost 1,69% per betaling, of 0,99% met een abonnement van 19 euro. Vanaf wanneer loont dat, en wat vragen vergelijkbare aanbieders?",
        "body": f"""
<p>SumUp is bekend van zijn goedkope kaartlezers. Je koopt het toestel en betaalt daarna per betaling. Er zijn twee formules.</p>
<h2>Betaal naar gebruik of Betalingen Plus</h2>
<ul>
<li><strong>Betaal naar gebruik:</strong> geen maandelijkse kost, 1,69% per betaling.</li>
<li><strong>Betalingen Plus:</strong> 19 euro per maand, 0,99% op kaarten van particulieren. Zakelijke kaarten, internationale kredietkaarten en American Express blijven 1,69%.</li>
</ul>
<h2>Vanaf wanneer loont het abonnement?</h2>
<p>Het verschil is 0,70%. Deel 19 euro door 0,007 en je komt uit op ongeveer 2.700 euro kaartomzet per maand. SumUp zelf raadt het abonnement aan vanaf 2.900 euro. Het abonnement is opzegbaar, wat handig is voor een seizoenszaak.</p>
<h2>De toestellen</h2>
<p>Solo Lite 34 euro, Solo met printer 109 euro en Terminal 169 euro, zonder btw. SumUp noemt Bancontact als betaalmethode, maar vermeldt er geen apart tarief voor.</p>
<h2>Alternatieven voor SumUp</h2>
<table>
<tr><th>Aanbieder</th><th>Zonder abonnement</th><th>Met abonnement</th></tr>
<tr><td>SumUp</td><td>1,69%</td><td>€ 19 per maand: 0,99%</td></tr>
<tr><td>myPOS</td><td>1,49%</td><td>€ 19: 0,99% · € 39: € 0,12 per Bancontact-betaling</td></tr>
<tr><td>Viva.com</td><td colspan="2">€ 0,14 per Bancontact-betaling, pakket van € 4,99 per maand</td></tr>
<tr><td>Worldline Tap on Mobile</td><td colspan="2">€ 0,13 per Belgische debetbetaling, zonder toestel en zonder maandkost</td></tr>
</table>
<p>Een percentage is voordelig bij kleine bedragen. Ontvang je vooral betalingen boven 10 euro, dan is een vast bedrag per betaling meestal goedkoper.</p>
{SRC}
""",
    },
    {
        "slug": "debetkaart-of-kredietkaart-kosten-handelaar",
        "cat": "kosten", "kw": "debetkaart, visa debit, wat is debetkaart",
        "title": "Debetkaart of kredietkaart: wat kost elke kaart jou als handelaar?",
        "summary": "Een debetkaart haalt het geld meteen van de rekening, een kredietkaart later. Voor jou als handelaar zit het verschil in de kost per betaling.",
        "body": f"""
<p>Voor je klant lijkt het weinig uit te maken met welke kaart hij betaalt. Op jouw factuur maakt het een groot verschil.</p>
<h2>Wat is een debetkaart?</h2>
<p>Met een debetkaart gaat het bedrag meteen van de zichtrekening van je klant. Bancontact is de bekendste in België. Ook Maestro, Debit Mastercard, V Pay en Visa Debit zijn debetkaarten. Veel Belgische bankkaarten dragen twee logo's: Bancontact en Visa Debit of Debit Mastercard.</p>
<h2>Wat is een kredietkaart?</h2>
<p>Bij een kredietkaart schiet de uitgever het bedrag voor en betaalt de klant later. Visa, Mastercard en American Express zijn de bekendste.</p>
<h2>Wat kost het jou?</h2>
<table>
<tr><th>Aanbieder</th><th>Belgische debetkaart</th><th>Kredietkaart van een particulier</th></tr>
<tr><td>Worldline</td><td>€ 0,13</td><td>1,40% + € 0,10</td></tr>
<tr><td>Viva.com</td><td>€ 0,14 (Bancontact)</td><td>1,69%</td></tr>
<tr><td>CCV</td><td>€ 0,075 tot € 0,240</td><td>vanaf 1,25%</td></tr>
<tr><td>myPOS One</td><td>1,49%</td><td>1,49%</td></tr>
</table>
<p>Een voorbeeld: een aankoop van 80 euro kost je bij Worldline 13 cent met Bancontact en 1,22 euro met een kredietkaart.</p>
<h2>Zakelijke en buitenlandse kaarten kosten meer</h2>
<p>Voor zakelijke kaarten en kaarten van buiten Europa rekent Worldline 1,20% extra. Bij myPOS One kosten zulke kaarten 2,69% in plaats van 1,49%, bij SumUp met abonnement 1,69% in plaats van 0,99%. Krijg je veel toeristen of zakelijke klanten, vraag dan uitdrukkelijk naar deze tarieven.</p>
<h2>Kan je kredietkaarten weigeren?</h2>
<p>Je moet minstens één elektronisch betaalmiddel aanbieden. Welke kaarten je aanvaardt, kies je zelf. Hang duidelijk uit welke kaarten welkom zijn.</p>
{SRC}
""",
    },
    {
        "slug": "betalingen-ontvangen-met-je-gsm",
        "cat": "zonder", "kw": "betalen met gsm, betalen met smartphone, tap to pay, betaalterminal via smartphone, soft pos, contactloos betalen",
        "title": "Betalingen ontvangen met je gsm: zo werkt Tap to Pay voor handelaars",
        "summary": "Je klanten betalen steeds vaker met hun gsm. Jij kan met je eigen smartphone ook betalingen ontvangen, zonder betaalterminal.",
        "body": f"""
<p>Betalen met de gsm is voor veel klanten gewoon geworden: telefoon of horloge tegen de terminal en klaar. Minder bekend is dat je als handelaar ook met je eigen smartphone betalingen kan aannemen. Aanbieders noemen dat Tap to Pay, Tap on Mobile of SoftPOS.</p>
<h2>Hoe werkt het?</h2>
<p>Je installeert de app van een betaalaanbieder, tikt het bedrag in en je klant houdt zijn kaart, telefoon of horloge tegen de achterkant van jouw toestel. Jouw smartphone doet het werk van de terminal. Je hebt een toestel met NFC nodig.</p>
<h2>Wat kost het?</h2>
<ul>
<li><strong>Worldline Tap on Mobile:</strong> geen maandelijkse kost en geen activatiekost. 0,13 euro per Belgische debetbetaling, 1,40% + 0,10 euro per kredietkaart. De app werkt op Android 12 of hoger; voor iPhone heeft Worldline een apart aanbod.</li>
<li><strong>myPOS:</strong> Tap to Pay zit in elke formule, aan het tarief van die formule: 1,49% zonder maandelijkse kost.</li>
<li><strong>Mollie:</strong> Tap to Pay op je eigen iPhone of Android-toestel, aan 1,50% voor Bancontact zonder maandelijkse kost.</li>
<li><strong>Axepta BNP Paribas Soft:</strong> de app is gratis, met een minimumfactuur van 5 euro per maand. De transactiekosten staan niet op de site.</li>
</ul>
<h2>Voor wie is het geschikt?</h2>
<ul>
<li>Je krijgt weinig kaartbetalingen of je start pas.</li>
<li>Je werkt bij klanten thuis, op een markt of op een evenement.</li>
<li>Je wil een reserve voor als je terminal uitvalt.</li>
</ul>
<h2>En de nadelen?</h2>
<ul>
<li>Alleen contactloze betalingen: een kaart insteken kan niet.</li>
<li>Geen papieren bonnetje. Het bewijs gaat per e-mail of blijft in de app.</li>
<li>Je telefoon moet opgeladen en bij de hand zijn. In een drukke zaak is een terminal praktischer.</li>
</ul>
<h2>Nog goedkoper: een QR-code</h2>
<p>Met een QR-code van Bancontact Pro betaal je 0,06 euro per betaling. Je klant heeft dan wel een app nodig, en je aanvaardt geen kaarten.</p>
{SRC}
""",
    },
    {
        "slug": "payconiq-voor-handelaars",
        "cat": "zonder", "kw": "payconiq, payconiq handelaar, payconiq voor handelaars",
        "title": "Payconiq voor handelaars: wat kost betalen met een QR-code vandaag?",
        "summary": "Veel handelaars zeggen nog Payconiq. Bij de banken heet de dienst voor handelaars vandaag Bancontact Pro. Dit kost ze en zo werkt ze.",
        "body": f"""
<p>Een QR-code aan de kassa die je klant met zijn telefoon scant: veel handelaars kennen dat als Payconiq. Wie er vandaag bij zijn bank naar zoekt, komt uit bij Bancontact Pro. Je klanten betalen met de app Bancontact Pay of met de app van hun eigen bank, via Bancontact of Wero.</p>
<h2>Wat kost het?</h2>
<ul>
<li><strong>In je zaak:</strong> 0,06 euro per betaling, zonder btw.</li>
<li><strong>Vaste kost:</strong> 18 euro per jaar, zonder btw.</li>
<li><strong>Online:</strong> 0,20 euro per betaling, volgens KBC.</li>
</ul>
<p>Je hebt geen toestel nodig en betaalt dus geen huur of aankoop.</p>
<h2>Hoe toon je de QR-code?</h2>
<ul>
<li>Met een vaste QR-sticker aan je kassa. Je klant tikt zelf het bedrag in.</li>
<li>Met een QR-code die je voor elk bedrag aanmaakt op je smartphone, tablet of pc.</li>
<li>Op het scherm van je kassa, als je kassasysteem dat ondersteunt.</li>
</ul>
<h2>De grenzen</h2>
<ul>
<li>Met de app Bancontact Pay kan een klant volgens Belfius tot 1.500 euro per betaling en 2.500 euro per dag betalen.</li>
<li>Je aanvaardt er geen betaalkaarten of kredietkaarten mee. Een klant zonder app kan niet betalen.</li>
</ul>
<h2>QR-code of betaalterminal?</h2>
<p>Voor een zaak met 341 betalingen per maand kost de QR-code ongeveer 22 euro per maand, als iedereen ermee betaalt. De goedkoopste terminal in onze berekening komt voor dezelfde zaak op ongeveer 61 euro. In de praktijk betaalt niet iedereen met een app. De meeste zaken hangen daarom een QR-code naast hun terminal: elke klant die scant, kost minder.</p>
<h2>Hoe vraag je het aan?</h2>
<p>Via je bank. Belfius, BNP Paribas Fortis en KBC hebben er elk een pagina over. Het contract sluit je online af.</p>
<p class="source">Bronnen: belfius.be, pagina Bancontact Pro, nagekeken op {CHECKED}; bnpparibasfortis.be en kbc.be, nagekeken op 23 november 2026.</p>
""",
    },
    {
        "slug": "webshop-starten-betaalmethoden",
        "cat": "online", "kw": "webshop starten, betaalmethoden, online betaalsysteem, bancontact webshop, betaalprovider webshop",
        "title": "Webshop starten: welke betaalmethoden heb je nodig en wat kosten ze?",
        "summary": "Wie een webshop start, moet een online betaalsysteem kiezen. Met Bancontact en kaarten bedien je de meeste Belgische klanten.",
        "body": f"""
<p>Een webshop bouwen is één ding, betaald worden een ander. Je hebt een betaalprovider nodig: een bedrijf dat de betalingen van je klanten verwerkt en het geld op je rekening zet.</p>
<h2>Welke betaalmethoden bied je aan?</h2>
<ul>
<li><strong>Bancontact.</strong> De gewone manier om in België online te betalen. Zonder Bancontact haken Belgische klanten af.</li>
<li><strong>Visa en Mastercard.</strong> Voor klanten die met een kredietkaart betalen en voor buitenlandse klanten.</li>
<li><strong>Extra's.</strong> Methoden zoals Apple Pay, PayPal of betalen op factuur kunnen later. Elke methode heeft een eigen tarief.</li>
</ul>
<h2>Wat kost een online betaling?</h2>
<table>
<tr><th>Aanbieder</th><th>Bancontact online</th><th>Visa en Mastercard (particulier, Europa)</th></tr>
<tr><td>Stripe</td><td>€ 0,35</td><td>1,5% + € 0,25</td></tr>
<tr><td>Mollie</td><td>€ 0,39</td><td>1,80% + € 0,25</td></tr>
<tr><td>Viva.com</td><td>€ 0,37</td><td>2,19% + € 0,24</td></tr>
<tr><td>myPOS One</td><td>1,99% + € 0,20</td><td>1,99% + € 0,20</td></tr>
<tr><td>myPOS Pro (€ 39 per maand)</td><td>0,50% + € 0,12</td><td>1,39% + € 0,12</td></tr>
<tr><td>SumUp</td><td colspan="2">2,50% per online betaling</td></tr>
</table>
<p>Bij Stripe geldt het kaarttarief voor standaardkaarten; premiumkaarten kosten meer.</p>
<h2>Een voorbeeld</h2>
<p>Een webshop met 3.750 euro omzet per maand en bestellingen van gemiddeld 45 euro krijgt ongeveer 83 bestellingen. Met de tarieven hierboven kost dat per maand ongeveer 43 euro bij Stripe, 49 euro bij Mollie, 57 euro bij Viva.com, 78 euro bij myPOS en 94 euro bij SumUp.</p>
<h2>Waar let je nog op?</h2>
<ol>
<li>Bestaat er een plug-in voor jouw webshopplatform, en kost die iets extra?</li>
<li>Hoe snel wordt het geld uitbetaald?</li>
<li>Kan je een bestelling makkelijk terugbetalen?</li>
<li>Verkoop je ook in een zaak? Dan kan één aanbieder voor beide handig zijn.</li>
</ol>
{SRC}
""",
    },
    {
        "slug": "kassasysteem-huren-of-kopen",
        "cat": "kassa", "kw": "kassasysteem, kassa huren",
        "title": "Kassasysteem huren of kopen: wat kost een kassa per maand?",
        "summary": "Een kassasysteem bestaat uit software, hardware en vaak een abonnement. Dit vragen leveranciers die hun prijs publiceren.",
        "body": f"""
<p>De prijs van een kassasysteem is moeilijker te vergelijken dan die van een betaalterminal. De ene leverancier verhuurt alles in één pakket, de andere verkoopt software per maand en laat je de hardware zelf kopen.</p>
<h2>Drie manieren om te betalen</h2>
<ul>
<li><strong>Alles huren.</strong> Eén bedrag per maand voor hardware, software en ondersteuning. Caresta vraagt 139 euro per maand zonder btw, plus 399 euro voor de installatie. Bij URBANPOS kosten de formules van het systeem RESTOMAX 149 tot 349 euro per maand; een kassa met betaalterminal huren kan er vanaf 49 euro per maand.</li>
<li><strong>Software per maand.</strong> Lightspeed Restaurant kost 89, 159 of 249 euro per maand, naargelang de formule. Een extra licentie kost 49 euro. De hardware komt erbij.</li>
<li><strong>Eén keer kopen.</strong> Sommige leveranciers verkopen de kassa zonder abonnement. Je betaalt dan meer bij de start en minder daarna.</li>
</ul>
<h2>Huren of kopen?</h2>
<p>Huren houdt je startkost laag en bevat meestal ondersteuning en vervanging. Kopen is op lange termijn vaak goedkoper, maar updates en herstellingen zijn dan voor jou. Vraag bij huur altijd naar de minimale looptijd.</p>
<h2>Horeca: de geregistreerde kassa</h2>
<p>Serveer je maaltijden, dan heb je vanaf een bepaalde omzet een geregistreerd kassasysteem met blackbox nodig. Vraag elke leverancier of zijn systeem daarvoor erkend is en of de blackbox in de prijs zit.</p>
<h2>Kies kassa en betaaloplossing samen</h2>
<p>Een kassa die het bedrag zelf naar de terminal stuurt, bespaart tijd en fouten. Vraag daarom eerst welke terminals je kassa ondersteunt, en reken dan uit wat die terminals je kosten.</p>
<p class="source">Prijzen van lightspeedhq.com, carestakassasystemen.be en urbanpos.be, nagekeken op {CHECKED}. De bronnen staan op de pagina <a href="../kassasystemen.html">Kassasystemen</a>.</p>
""",
    },

    {
        "slug": "wat-kost-een-betaalterminal",
        "cat": "kosten",
        "title": "Wat kost een betaalterminal echt? De drie delen van je factuur",
        "summary": "Toestel, vaste kosten en kosten per betaling: wie ze apart bekijkt, kan offertes eindelijk vergelijken.",
        "body": f"""
<p>Een offerte voor een betaalterminal lijkt vaak ingewikkelder dan ze is. Bijna elke aanbieder rekent drie dingen aan. Leg ze naast elkaar en je ziet snel wie voor jouw zaak het goedkoopst is.</p>
<h2>1. Het toestel</h2>
<p>Je koopt het toestel of je huurt het. Kopen kan al vanaf 34 euro voor een kaartlezer die met je smartphone werkt (SumUp Solo Lite) en loopt op tot 649 euro voor een volwaardige terminal (Worldline Saturn 1000F2). Huren kost bij de klassieke aanbieders ongeveer 30 tot 45 euro per maand: 29,35 euro voor de CCV Compact A77 en 36 euro voor de Saturn van Worldline.</p>
<h2>2. De vaste kosten per maand</h2>
<p>Dat is alles wat je betaalt, ook als er geen klant komt: de huur, een servicecontract, een abonnement of een jaarlijkse bijdrage. Worldline rekent bijvoorbeeld een compliancekost van 60 euro per jaar. SumUp en myPOS hebben een formule zonder vaste kosten en een abonnement van 19 euro per maand met een lager tarief per betaling.</p>
<h2>3. De kosten per betaling</h2>
<p>Hier zit het grootste verschil. Er zijn twee systemen:</p>
<ul>
<li><strong>Een vast bedrag per betaling.</strong> Worldline vraagt 0,13 euro per Bancontact-betaling, Viva.com 0,14 euro. Het bedrag van de aankoop speelt geen rol.</li>
<li><strong>Een percentage van het bedrag.</strong> SumUp vraagt 1,69%, myPOS 1,49% in de formule zonder abonnement.</li>
</ul>
<p>Kredietkaarten kosten bijna overal een percentage, soms met een vast bedrag erbovenop.</p>
<h2>Wat betekent dat voor jou?</h2>
<p>Het hangt af van twee cijfers: hoeveel betalingen je per maand krijgt en hoe groot ze gemiddeld zijn. Een bakker met veel kleine bedragen komt anders uit dan een kledingwinkel met weinig grote. Onze rekentool doet die som voor elke aanbieder.</p>
{SRC}
""",
    },
    {
        "slug": "vast-bedrag-of-percentage",
        "cat": "kosten",
        "title": "Vast bedrag of percentage per betaling: waar ligt het kantelpunt?",
        "summary": "Bij kleine bedragen wint het percentage, bij grote het vaste bedrag. Met één deling weet je waar jij staat.",
        "body": f"""
<p>De ene aanbieder vraagt een vast bedrag per Bancontact-betaling, de andere een percentage. Welke goedkoper is, hangt af van het bedrag dat je klant betaalt.</p>
<h2>De som</h2>
<p>Deel het vaste bedrag door het percentage. De uitkomst is het aankoopbedrag waarbij beide evenveel kosten.</p>
<ul>
<li>0,13 euro (Worldline) tegenover 1,69% (SumUp zonder abonnement): 0,13 gedeeld door 0,0169 is ongeveer 7,70 euro.</li>
<li>0,14 euro (Viva.com) tegenover 1,49% (myPOS One): ongeveer 9,40 euro.</li>
</ul>
<p>Betaalt je klant gemiddeld minder dan dat bedrag, dan is het percentage goedkoper per betaling. Betaalt hij meer, dan wint het vaste bedrag. Bij een aankoop van 50 euro kost 1,69% al 0,85 euro, tegenover 0,13 euro met een vast bedrag.</p>
<h2>Vergeet de vaste kosten niet</h2>
<p>De som hierboven gaat alleen over de kost per betaling. Aanbieders met een vast bedrag per betaling rekenen vaak ook huur of een bijdrage aan. Bij weinig betalingen per maand kan een percentage zonder vaste kosten daardoor toch goedkoper zijn, ook bij grotere bedragen.</p>
<h2>Kleine bedragen: let op uitzonderingen</h2>
<p>CCV rekent de eerste 1.000 Bancontact-betalingen tot 5 euro per maand niet aan. Voor een krantenwinkel of een broodjeszaak kan dat veel schelen.</p>
<p>De rekentool houdt met al deze regels rekening en toont de berekening per aanbieder.</p>
{SRC}
""",
    },
    {
        "slug": "betaalterminal-huren-of-kopen",
        "cat": "zaak",
        "title": "Betaalterminal huren of kopen: zo reken je het uit",
        "summary": "Huren spreidt de kost en bevat service. Kopen is na een tijd goedkoper, als het toestel lang genoeg meegaat.",
        "body": f"""
<p>Bij de klassieke aanbieders kan je een terminal huren of kopen. Bij de goedkope kaartlezers is kopen de enige optie, maar daar gaat het om enkele tientallen euro's.</p>
<h2>Een voorbeeld</h2>
<p>De Saturn 1000F2 van Worldline kost 649 euro zonder btw, of 36 euro huur per maand. In de huur zitten service, een simkaart met mobiele data en een vervangtoestel binnen één werkdag. Wie koopt, kan een servicecontract nemen; Worldline vermeldt daarvoor 16 euro per maand.</p>
<p>Met dat servicecontract erbij bespaar je als koper 20 euro per maand tegenover huren. De aankoopprijs van 649 euro heb je dan na ongeveer 32 maanden terugverdiend. Zonder servicecontract gaat het sneller, maar dan sta je er bij een defect alleen voor.</p>
<h2>Wanneer huren?</h2>
<ul>
<li>Je start en wil je geld in je zaak houden.</li>
<li>Je weet nog niet of je over een jaar hetzelfde toestel nodig hebt.</li>
<li>Je wil dat een defect toestel snel vervangen wordt zonder extra kost.</li>
</ul>
<h2>Wanneer kopen?</h2>
<ul>
<li>Je zaak draait stabiel en je houdt het toestel minstens drie jaar.</li>
<li>Je hebt een eenvoudige kaartlezer nodig. Die kost minder dan drie maanden huur van een klassieke terminal.</li>
</ul>
<h2>Kijk naar de looptijd</h2>
<p>Een huurcontract loopt meestal een vaste periode. Bij CCV is dat 12 maanden. Lees voor je tekent wanneer en hoe je kan opzeggen.</p>
{SRC}
""",
    },
    {
        "slug": "terminal-smartphone-of-qr-code",
        "cat": "zonder",
        "title": "Terminal, smartphone of QR-code: welke betaaloplossing past bij jouw zaak?",
        "summary": "Je hebt niet altijd een toestel nodig om elektronisch betaald te worden. De vier opties naast elkaar.",
        "body": f"""
<p>Een betaalterminal is de bekendste manier om elektronisch betaald te worden, maar niet de enige. Welke oplossing past, hangt af van waar je klant betaalt en hoe vaak.</p>
<h2>Vaste terminal</h2>
<p>Staat aan de toonbank, hangt aan de stroom en werkt via je internetkabel. Gemaakt om de hele dag te draaien en kan meestal met je kassa samenwerken. De logische keuze voor een winkel met één afrekenpunt.</p>
<h2>Mobiele terminal of kaartlezer</h2>
<p>Heeft een batterij en werkt via wifi of een simkaart. Je neemt hem mee naar de tafel, het terras of de markt. De goedkoopste kaartlezers werken via een app op je telefoon en kosten enkele tientallen euro's.</p>
<h2>Je smartphone als terminal</h2>
<p>Met een app neem je contactloze betalingen aan op je eigen telefoon, zonder extra toestel. Bij Worldline heet dat Tap on Mobile: geen maandelijkse kosten en vanaf 0,13 euro per transactie. Bij myPOS zit Tap to Pay in elke formule. Handig voor wie weinig betalingen krijgt, op verplaatsing werkt of een reserve wil.</p>
<h2>QR-code</h2>
<p>Je klant scant een QR-code met zijn bankapp en bevestigt het bedrag. Met Bancontact Pro kost dat 0,06 euro per betaling en 18 euro per jaar, zonder btw. Je hebt geen toestel nodig. Het nadeel: je aanvaardt er geen betaalkaarten of kredietkaarten mee, en je klant heeft zijn telefoon en een app nodig.</p>
<h2>Combineren mag</h2>
<p>Veel zaken hangen een QR-sticker naast hun terminal. Wie met de app betaalt, kost je dan minder, en je hebt een reserve als de terminal uitvalt.</p>
<p>In de rekentool kies je hoe je betalingen wil aannemen en zie je wat elke oplossing per maand kost.</p>
{SRC}
""",
    },
    {
        "slug": "online-betalingen-wat-kost-het",
        "cat": "online",
        "title": "Online betalingen in je webshop: wat kost het?",
        "summary": "Online betaal je per bestelling een vast bedrag, een percentage of beide. Zo lees je de tarieven.",
        "body": f"""
<p>Een betaling in je webshop kost meer dan dezelfde betaling aan een terminal. Daar staat tegenover dat je geen toestel nodig hebt en meestal geen vaste kosten betaalt.</p>
<h2>Hoe zijn de tarieven opgebouwd?</h2>
<p>De meeste aanbieders rekenen per geslaagde betaling. Er zijn drie vormen:</p>
<ul>
<li><strong>Een vast bedrag.</strong> Viva.com vraagt 0,37 euro per online Bancontact-betaling.</li>
<li><strong>Een percentage.</strong> SumUp vraagt 2,50% per online betaling.</li>
<li><strong>Een percentage plus een vast bedrag.</strong> myPOS vraagt in de formule zonder abonnement 1,99% + 0,20 euro. Voor kaarten van Visa en Mastercard rekent Viva.com 2,19% + 0,24 euro.</li>
</ul>
<h2>Kleine bestellingen: let op het vaste bedrag</h2>
<p>Bij een bestelling van 10 euro is 0,37 euro al 3,7% van het bedrag. Bij een bestelling van 100 euro is het 0,37%. Verkoop je vooral kleine bedragen, dan weegt het vaste deel zwaar door.</p>
<h2>Bancontact of kaart?</h2>
<p>In België betalen veel klanten online met Bancontact. Die betaling heeft bij sommige aanbieders een eigen, lager tarief dan een kredietkaart. Kijk dus naar beide tarieven en schat hoeveel van je klanten met elk betalen.</p>
<h2>Alleen Bancontact aanbieden?</h2>
<p>Met Bancontact Pro kost een online betaling volgens KBC 0,20 euro, plus 18 euro per jaar. Je aanvaardt dan geen kredietkaarten. Voor een webshop met alleen Belgische klanten kan dat volstaan.</p>
<h2>Verkoop je ook in een zaak?</h2>
<p>Dan kan één aanbieder voor beide handig zijn: één overzicht en één uitbetaling. Het is niet altijd het goedkoopst. De rekentool toont de twee lijsten naast elkaar.</p>
{SRC}
""",
    },
    {
        "slug": "elektronisch-betalen-verplicht",
        "cat": "kassa",
        "title": "Elektronisch betalen aanbieden: wat moet je als ondernemer?",
        "summary": "Elke onderneming moet haar klanten een elektronische betaalmogelijkheid geven. Een terminal is één manier.",
        "body": """
<p>Ondernemingen in België moeten consumenten minstens één manier geven om elektronisch te betalen. Voor wie start, is dat een van de eerste dingen om te regelen.</p>
<h2>Moet het een betaalterminal zijn?</h2>
<p>Nee. De regel gaat over een elektronisch betaalmiddel, niet over een bepaald toestel. Een terminal is de bekendste oplossing, maar een betaling via een QR-code of een app telt ook. Cash mag je blijven aannemen.</p>
<h2>Waarom toch een terminal?</h2>
<ul>
<li>Klanten zijn het gewend: kaart of telefoon tegen het toestel en klaar.</li>
<li>Je aanvaardt ook kredietkaarten en buitenlandse kaarten.</li>
<li>Een terminal kan samenwerken met je kassa.</li>
</ul>
<h2>Wat kost het minimum?</h2>
<p>De goedkoopste kaartlezers kosten enkele tientallen euro's, zonder abonnement. Je betaalt dan alleen een percentage per betaling. Voor een zaak met weinig kaartbetalingen is dat vaak de voordeligste start.</p>
<h2>Mag je de kost doorrekenen?</h2>
<p>De kost van een kaartbetaling aan je klant doorrekenen mag niet. Reken de transactiekosten dus mee in je prijzen.</p>
<p class="source">Dit artikel is een algemene samenvatting en geen juridisch advies. De precieze regels vind je bij de FOD Economie. We hebben deze tekst niet door een jurist laten nalezen.</p>
""",
    },
    {
        "slug": "overstappen-naar-andere-aanbieder",
        "cat": "zaak",
        "title": "Overstappen naar een andere terminalaanbieder in vijf stappen",
        "summary": "Een oud contract is zelden het goedkoopste. Zo stap je over zonder een dag zonder terminal te zitten.",
        "body": f"""
<p>Wie al jaren dezelfde terminal heeft, betaalt vaak een tarief van toen. Overstappen is minder werk dan het lijkt, als je de volgorde respecteert.</p>
<h2>1. Zoek je contract en je laatste factuur</h2>
<p>Noteer wat je per maand vast betaalt, wat een betaling kost en wanneer je contract afloopt. Zonder die cijfers kan je niets vergelijken.</p>
<h2>2. Kijk naar de opzegtermijn</h2>
<p>Bij huur loopt het contract meestal een vaste periode. CCV vermeldt bijvoorbeeld een huurcontract van 12 maanden dat je tot drie maanden voor het einde kan opzeggen; daarna loopt het door met een opzegtermijn van drie maanden. Bij aanbieders zonder contract, zoals SumUp, stop je wanneer je wil.</p>
<h2>3. Reken uit wat de andere aanbieders kosten</h2>
<p>Vul in de rekentool je kaartomzet en je gemiddelde ticket in en duid je huidige aanbieder aan. Je ziet het verschil per maand.</p>
<h2>4. Bestel de nieuwe terminal vóór je opzegt</h2>
<p>Test het nieuwe toestel een week naast het oude. Controleer of het geld correct op je rekening komt en of de koppeling met je kassa werkt.</p>
<h2>5. Zeg schriftelijk op en stuur het oude toestel terug</h2>
<p>Vraag een bevestiging van de einddatum. Een gehuurd toestel moet je terugsturen; bewaar het verzendbewijs.</p>
<h2>Loont het altijd?</h2>
<p>Nee. Is het verschil klein, dan is de moeite het niet waard. Je kan met de cijfers uit de rekentool ook gewoon een beter tarief vragen aan je huidige aanbieder.</p>
{SRC}
""",
    },
    {
        "slug": "kassa-en-betaalterminal-koppelen",
        "cat": "kassa",
        "title": "Kassa en betaalterminal koppelen: waarom en hoe",
        "summary": "Met een koppeling tik je het bedrag maar één keer in. Niet elke terminal werkt met elke kassa.",
        "body": """
<p>In veel zaken staan kassa en betaalterminal los van elkaar. Je tikt het bedrag in op de kassa en daarna nog eens op de terminal. Dat werkt, maar het kost tijd en het gaat af en toe mis.</p>
<h2>Wat doet een koppeling?</h2>
<p>De kassa stuurt het bedrag zelf naar de terminal. Je klant betaalt, en de kassa weet meteen dat de betaling gelukt is. Aan het einde van de dag klopt je kassa met wat er op je rekening komt.</p>
<h2>De voordelen</h2>
<ul>
<li>Geen tikfouten: 15,00 euro wordt nooit 1,50 euro.</li>
<li>Sneller afrekenen op drukke momenten.</li>
<li>Minder werk bij het afsluiten van de dag.</li>
</ul>
<h2>Twee manieren</h2>
<ul>
<li><strong>Een kassa met eigen betalingen.</strong> Sommige kassasystemen bieden zelf betaalverwerking aan. Kassa en terminal komen dan van dezelfde leverancier.</li>
<li><strong>Een losse terminal die met je kassa werkt.</strong> Je kiest de terminal apart. Vraag je kassaleverancier welke terminals hij ondersteunt.</li>
</ul>
<h2>Vragen voor je tekent</h2>
<ol>
<li>Met welke terminals werkt mijn kassa?</li>
<li>Kost de koppeling iets extra, eenmalig of per maand?</li>
<li>Wie bel ik als het niet werkt: de kassa of de terminal?</li>
<li>Kan ik later van terminal veranderen zonder een nieuwe kassa?</li>
</ol>
<p>Op de pagina <a href="../kassasystemen.html">Kassasystemen</a> vind je leveranciers, met de prijs als ze die publiceren.</p>
""",
    },
    {
        "slug": "geregistreerde-kassa-horeca",
        "cat": "kassa",
        "title": "De geregistreerde kassa in de horeca: wat je moet vragen aan je leverancier",
        "summary": "Wie maaltijden serveert, heeft vanaf een bepaalde omzet een geregistreerd kassasysteem nodig. Zo pak je de keuze aan.",
        "body": """
<p>In de horeca is de kassa geen vrije keuze. Zaken die maaltijden serveren, moeten vanaf een bepaalde omzet een geregistreerd kassasysteem gebruiken, ook wel de witte kassa genoemd. Volgens het offerteplatform Bobex ligt die grens op 25.000 euro omzet per jaar uit maaltijden, zonder drank en zonder btw.</p>
<h2>Wat is een geregistreerde kassa?</h2>
<p>Het is een kassasysteem dat elke verkoop vastlegt in een aparte module, de blackbox of fiscale datamodule. De gegevens kunnen achteraf niet gewijzigd worden.</p>
<h2>Vragen voor je leverancier</h2>
<ol>
<li>Is het systeem erkend als geregistreerde kassa, en voor de nieuwste versie van de regels?</li>
<li>Zit de blackbox in de prijs, of komt die erbij?</li>
<li>Wie doet de installatie en de aanmelding bij de overheid?</li>
<li>Wat kost het systeem per maand, alles inbegrepen?</li>
<li>Met welke betaalterminals werkt het?</li>
</ol>
<h2>Kies kassa en terminal samen</h2>
<p>Een horecazaak rekent af aan tafel, aan de toog en soms op het terras. Een mobiele terminal die met de kassa samenwerkt, bespaart elke dienst heel wat stappen. Bekijk daarom eerst welke terminals je kassa ondersteunt en reken dan uit wat ze kosten.</p>
<p class="source">Bron voor de omzetgrens: bobex.be, pagina over kassasystemen, geraadpleegd op 23 november 2026. Dit artikel is geen fiscaal advies. Vraag je boekhouder of de FOD Financiën of de verplichting voor jouw zaak geldt.</p>
""",
    },
    {
        "slug": "offertes-vergelijken-checklist",
        "cat": "kosten",
        "title": "Offertes voor een betaalterminal vergelijken: de checklist",
        "summary": "Tien vragen die elke offerte moet beantwoorden. Staat het er niet in, vraag het dan na voor je tekent.",
        "body": """
<p>Twee offertes voor een betaalterminal zien er zelden hetzelfde uit. Met deze lijst zet je ze toch naast elkaar.</p>
<h2>Het toestel</h2>
<ol>
<li>Huur ik of koop ik, en voor welk bedrag?</li>
<li>Is het een vast of een mobiel toestel, en zit er een simkaart bij?</li>
</ol>
<h2>De vaste kosten</h2>
<ol start="3">
<li>Wat betaal ik elke maand, ook zonder één betaling?</li>
<li>Zijn er jaarlijkse kosten of bijdragen?</li>
<li>Wat kost de installatie of de levering?</li>
</ol>
<h2>De kosten per betaling</h2>
<ol start="6">
<li>Wat kost een Bancontact-betaling: een vast bedrag of een percentage?</li>
<li>Wat kost een kredietkaart, een zakelijke kaart en een kaart van buiten Europa?</li>
</ol>
<h2>Het contract</h2>
<ol start="8">
<li>Hoe lang loopt het contract en hoe zeg ik op?</li>
<li>Hoe snel staat het geld op mijn rekening?</li>
<li>Zijn de prijzen met of zonder btw?</li>
</ol>
<h2>Reken het om naar één bedrag</h2>
<p>Tel de vaste kosten per maand op en reken de kosten per betaling uit met je eigen cijfers: je kaartomzet en je gemiddelde ticket. Zo krijg je per offerte één maandbedrag. Dat is precies wat de rekentool doet voor de aanbieders met publieke prijzen.</p>
<p>Een bedrag dat veel lager ligt dan de rest? Kijk dan of het om een tijdelijke actie gaat en wat de prijs daarna wordt.</p>
""",
    },
]

CTA = f"""<aside class="closing">
  <h2>Wat kost betaald worden voor jouw zaak?</h2>
  <p>Enkele korte vragen. Je ziet per aanbieder de geschatte maandkost, met de berekening erbij.</p>
  <a class="btn primary" href="../index.html#quiz">{CTA_LABEL}</a>
</aside>
"""


def minutes(body: str) -> int:
    return max(2, round(len(body.split()) / 200))


def build() -> None:
    OUT.mkdir(exist_ok=True)
    by_slug = {a["slug"]: a for a in ARTICLES}
    items = {key: [] for key, _ in CATS}
    for a in ARTICLES:
        slug = a["slug"]
        path = f"blog/{slug}.html"
        esc_title = html.escape(a["title"])
        esc_sum = html.escape(a["summary"])
        mins = minutes(a["body"])
        faqs = FAQ[slug]
        related = "".join(
            f'<li><a href="{r}.html">{html.escape(by_slug[r]["title"])}</a></li>' for r in RELATED[slug])
        related += "".join(f'<li><a href="{href}">{html.escape(label)}</a></li>' for label, href in EXTRA_LINKS.get(slug, []))
        ld = [
            {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["summary"],
             "datePublished": FIRST_BATCH if slug in OLD else SECOND_BATCH, "dateModified": MODIFIED,
             "inLanguage": "nl-BE", "image": SITE + "assets/og.jpg", "mainEntityOfPage": SITE + path,
             "author": ORG, "publisher": ORG},
            faq_ld(faqs),
            breadcrumbs([("Home", ""), ("Blog", "blog/"), (a["title"], path)]),
        ]
        page = (
            head(a["title"] + " | " + BRAND, a["summary"], "../", "blog", path=path, jsonld=ld, og_type="article")
            + '<article class="post">\n'
            + '<p class="back"><a href="index.html">Alle artikels</a></p>\n'
            + f"<h1>{esc_title}</h1>\n"
            + f'<p class="meta">Bijgewerkt op {DATE}, {mins} minuten lezen</p>\n'
            + f'<p class="intro">{esc_sum}</p>\n'
            + a["body"].strip()
            + "\n"
            + faq_html(faqs)
            + f'<section class="related"><h2>Lees ook</h2>\n<ul>{related}</ul></section>\n'
            + "</article>\n"
            + CTA
            + foot("../")
        )
        (OUT / f"{slug}.html").write_text(page, encoding="utf-8")
        items[a["cat"]].append(
            f'<li><a href="{slug}.html"><h3>{esc_title}</h3></a>'
            f"<p>{esc_sum}</p><p class=\"meta\">{mins} minuten lezen</p></li>"
        )
    sections = "".join(
        f'<section class="blog-cat"><h2>{label}</h2>\n<ul class="posts">\n' + "\n".join(items[key]) + "\n</ul></section>\n"
        for key, label in CATS if items[key]
    )
    index = (
        head("Blog | " + BRAND, "Praktische artikels over betaaloplossingen voor ondernemers in België: terminal, smartphone, QR-code en webshop.", "../", "blog", path="blog/",
             jsonld=[breadcrumbs([("Home", ""), ("Blog", "blog/")])])
        + '<div class="page-head"><h1>Een betaaloplossing kiezen, zonder jargon</h1>'
        + f'<p class="lead">{len(ARTICLES)} artikels over terminals, betalen via smartphone, QR-codes, online betalingen en je kassa.</p></div>\n'
        + sections
        + CTA
        + foot("../")
    )
    (OUT / "index.html").write_text(index, encoding="utf-8")
    print(f"Built {len(ARTICLES)} articles in {OUT}")


if __name__ == "__main__":
    build()
