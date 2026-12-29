#!/usr/bin/env python3
"""Builds the provider pages (aanbieders/), versus pages (vergelijk/), sector
pages (sectoren/), and sitemap.xml and robots.txt.

Run from the repository root, after build_pages.py and build_blog.py:
    python3 tools/build_seo_pages.py

Needs Node: every amount on these pages is calculated by assets/quiz.js through
tools/export_data.js, with the tariffs in assets/quiz-config.js. The texts below
only add what the provider's own page says (see the sources on each page).
"""
import html
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_blog import ARTICLES  # noqa: E402
from build_pages import ONLINE, SOFT, TERMINALS  # noqa: E402
from layout import BRAND, CHECKED, CTA_LABEL, PROVIDER_SLUGS, SITE, breadcrumbs, faq_html, faq_ld, foot, head  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLES = {a["slug"]: a["title"] for a in ARTICLES}

# ---------------------------------------------------------------- scenarios

STORE = [  # (label, omzet, ticket)
    ("Starter: € 1.500 kaartomzet per maand, gemiddeld € 22", "o1", "t3"),
    ("Winkel: € 7.500 per maand, gemiddeld € 22", "o3", "t3"),
    ("Veel kleine bedragen: € 7.500 per maand, gemiddeld € 4", "o3", "t1"),
    ("Grotere zaak: € 17.500 per maand, gemiddeld € 45", "o4", "t4"),
]
WEB = [
    ("Kleine webshop: € 1.500 per maand, bestellingen van € 22", "o1", "t3"),
    ("Webshop: € 3.750 per maand, bestellingen van € 45", "o2", "t4"),
    ("Grotere webshop: € 17.500 per maand, bestellingen van € 45", "o4", "t4"),
]


def store(omzet, ticket, typ="beide"):
    return {"kanaal": "winkel", "sector": "winkel", "omzet": omzet, "ticket": ticket, "type": typ, "kassa": "nee", "huidig": "geen"}


def web(omzet, ticket):
    return {"kanaal": "online", "sector": "winkel", "omzetOnline": omzet, "ticketOnline": ticket, "huidig": "geen"}


# ---------------------------------------------------------------- content

# slug: (config id, name, title, intro, extra facts, related blog slugs, faq)
PROVIDERS = {
    "worldline": ("worldline", "Worldline", "Worldline: tarieven en maandkost van de betaalterminal",
        "Worldline verhuurt en verkoopt betaalterminals en biedt met Tap on Mobile een app voor je smartphone aan. De tarieven staan op de eigen site.",
        ["Bij huur van de Saturn 1000F2 zijn service, simkaart met mobiele data en een vervangtoestel binnen één werkdag inbegrepen.",
         "Jaarlijkse compliancekost bij de terminal: 60 euro. Op de pagina van Tap on Mobile staat geen jaarlijkse kost.",
         "Zakelijke kaarten en kaarten van buiten Europa: 1,20% extra.",
         "De looptijd van het huurcontract staat niet op de productpagina. Vraag ze na."],
        ["betaalterminal-huren-of-kopen", "bancontact-terminal-kosten", "betalingen-ontvangen-met-je-gsm"],
        [("Wat kost een betaalterminal van Worldline?", "De Saturn 1000F2 kost 36 euro huur per maand of 649 euro zonder btw bij aankoop. Daarbij komen 60 euro per jaar en de kosten per betaling."),
         ("Hoeveel kost een Bancontact-betaling bij Worldline?", "0,13 euro per betaling met Bancontact of een Belgische debetkaart. Een kredietkaart kost 1,40% + 0,10 euro."),
         ("Wat is Worldline Tap on Mobile?", "Een app waarmee je contactloze betalingen aanneemt op je Android-smartphone, zonder maandelijkse kost of activatiekost.")]),
    "ccv": ("ccv", "CCV", "CCV: tarieven en maandkost van de betaalterminal",
        "CCV verhuurt en verkoopt vaste en mobiele betaalterminals. De prijs per debetbetaling daalt naarmate je er meer verwerkt.",
        ["Huurcontract van 12 maanden. Opzeggen kan tot drie maanden voor het einde; daarna loopt het contract door met een opzegtermijn van drie maanden.",
         "De eerste 1.000 Bancontact-betalingen tot 5 euro per maand zijn gratis, daarna 0,02 euro.",
         "Eenmalige stabiliteitstoeslag van 27,50 euro per toestel.",
         "Op de dag van nakijken liep er een tijdelijke actie voor kleine Bancontact-betalingen tot 15 euro. Acties tellen niet mee in onze berekening."],
        ["ccv-betaalterminal-prijzen", "bancontact-terminal-kosten", "overstappen-naar-andere-aanbieder"],
        [("Wat kost een CCV-betaalterminal per maand?", "De huur begint bij 29,35 euro per maand voor de mobiele Compact A77 en bij 42,85 euro voor de vaste Duo-Base, plus de kosten per betaling."),
         ("Hoe lang loopt een contract bij CCV?", "Een huurcontract loopt 12 maanden en is opzegbaar tot drie maanden voor het einde."),
         ("Voor wie is CCV voordelig?", "In onze berekening vooral voor zaken met veel kleine Bancontact-betalingen, omdat de eerste 1.000 betalingen tot 5 euro per maand gratis zijn.")]),
    "sumup": ("sumup", "SumUp", "SumUp: tarieven, abonnement en maandkost",
        "SumUp verkoopt kaartlezers en terminals zonder huur. Je betaalt een percentage per betaling, met of zonder abonnement.",
        ["Geen contract: het abonnement Betalingen Plus is op elk moment opzegbaar.",
         "Toestellen zonder btw: Solo Lite 34 euro, Solo met printer 109 euro, Terminal 169 euro.",
         "Zakelijke en premium kaarten, internationale kredietkaarten en American Express kosten ook met abonnement 1,69%.",
         "SumUp noemt Bancontact als betaalmethode, maar vermeldt er geen apart tarief voor."],
        ["sumup-abonnement-en-alternatieven", "betaalterminal-zonder-abonnement", "kaartlezer-betaalterminal-betaalautomaat"],
        [("Wat kost SumUp per betaling?", "1,69% zonder abonnement. Met Betalingen Plus (19 euro per maand) is het 0,99% voor kaarten van particulieren. Online betalingen kosten 2,50%."),
         ("Heeft SumUp een maandelijkse kost?", "Alleen als je het abonnement Betalingen Plus neemt. De formule Betaal naar gebruik heeft geen maandelijkse kost."),
         ("Wat kost een kaartlezer van SumUp?", "De Solo Lite kost 34 euro zonder btw en werkt met je smartphone.")]),
    "mypos": ("mypos", "myPOS", "myPOS: tarieven en maandkost van de drie formules",
        "myPOS heeft drie formules voor betalingen aan de terminal en online. De duurste formule rekent een vast bedrag per Bancontact-betaling.",
        ["Geen contract op lange termijn volgens myPOS.",
         "Tap to Pay op je telefoon is in elke formule inbegrepen.",
         "Andere kaarten, zoals zakelijke kaarten en American Express: 2,69% (One), 2,49% (Plus) of 2,29% (Pro).",
         "De prijs van de toestellen staat niet op de tarievenpagina."],
        ["betaalterminal-zonder-abonnement", "sumup-abonnement-en-alternatieven", "betalingen-ontvangen-met-je-gsm"],
        [("Wat kost myPOS per maand?", "One heeft geen maandelijkse kost, Plus kost 19 euro en Pro 39 euro per maand. Daarbij komen de kosten per betaling."),
         ("Hoeveel kost een Bancontact-betaling bij myPOS?", "1,49% in de formule One, 0,99% in Plus en 0,12 euro in Pro."),
         ("Welke formule van myPOS is het goedkoopst?", "Dat hangt af van je omzet. Bij lage omzet One, bij hogere omzet en grotere bedragen Pro. De tabel op deze pagina toont het per voorbeeld.")]),
    "viva": ("viva", "Viva.com", "Viva.com: tarieven en maandkost in de zaak en online",
        "Viva.com publiceert een tarievenpagina voor België, met een vast bedrag per Bancontact-betaling in de zaak en online.",
        ["Pakketten van 0 tot 19,99 euro per maand, naargelang het aantal terminals. Het Zero-pakket heeft een minimumbedrag van 4,99 euro per maand.",
         "De toestellen en hun prijs staan niet op de tarievenpagina.",
         "Tarieven geldig vanaf 3 december 2026 volgens de pagina.",
         "Sommige webshop-plug-ins kosten 0,35% extra."],
        ["bancontact-terminal-kosten", "online-betalingen-wat-kost-het", "vast-bedrag-of-percentage"],
        [("Hoeveel kost een Bancontact-betaling bij Viva.com?", "0,14 euro per betaling in de zaak en 0,37 euro per online betaling."),
         ("Heeft Viva.com een maandelijkse kost?", "De pakketten kosten 0 tot 19,99 euro per maand. Het pakket zonder maandprijs heeft een minimumbedrag van 4,99 euro per maand."),
         ("Wat kost een terminal van Viva.com?", "Dat staat niet op de tarievenpagina. Vraag het na voor je de maandkost vergelijkt.")]),
    "mollie": ("mollie", "Mollie", "Mollie: tarieven voor de terminal en online betalingen",
        "Mollie is bekend van online betalingen voor webshops en verkoopt ook terminals. De Belgische prijspagina vermeldt de tarieven voor beide.",
        ["Toestellen: Tap-terminal 95 euro, mobiele of vaste terminal 350 euro. Met Tap to Pay op je eigen smartphone heb je geen toestel nodig.",
         "Voor online betalingen is er geen maandelijkse kost en geen opstartkost.",
         "In de formule Pro (20 euro per maand) is één terminal inbegrepen."],
        ["webshop-starten-betaalmethoden", "online-betalingen-wat-kost-het", "betaalterminal-zonder-abonnement"],
        [("Wat kost een online Bancontact-betaling bij Mollie?", "0,39 euro per betaling. Visa en Mastercard van particulieren uit Europa kosten 1,80% + 0,25 euro."),
         ("Wat kost Mollie aan de terminal?", "Zonder maandelijkse kost 1,50% voor lokale debetkaarten zoals Bancontact. Met Pro (20 euro per maand) 0,15 euro + 0,20%."),
         ("Heeft Mollie een maandelijkse kost?", "Niet voor online betalingen. Voor de terminal kies je tussen Pay as you go zonder maandkost en Pro voor 20 euro per maand.")]),
    "stripe": ("stripe", "Stripe", "Stripe: tarieven voor online betalingen in België",
        "Stripe is een betaalplatform voor webshops en apps. De Belgische prijspagina vermeldt een vast bedrag voor Bancontact en een percentage voor kaarten.",
        ["Geen opstartkost. Voor grote volumes biedt Stripe tarieven op maat.",
         "Het kaarttarief van 1,5% + 0,25 euro geldt voor standaardkaarten uit de Europese Economische Ruimte. Kaarten uit het Verenigd Koninkrijk kosten 2,5% + 0,25 euro.",
         "Stripe Terminal (betalingen in de zaak): 1,4% + 0,10 euro voor kaarten uit de Europese Economische Ruimte, kaartlezers vanaf 59 euro. Een tarief voor Bancontact aan de terminal staat niet op de pagina."],
        ["webshop-starten-betaalmethoden", "online-betalingen-wat-kost-het", "debetkaart-of-kredietkaart-kosten-handelaar"],
        [("Wat kost een online Bancontact-betaling bij Stripe?", "0,35 euro per geslaagde betaling."),
         ("Wat kost een kaartbetaling bij Stripe?", "1,5% + 0,25 euro voor standaardkaarten uit de Europese Economische Ruimte."),
         ("Kan ik Stripe ook in mijn zaak gebruiken?", "Stripe Terminal bestaat, maar op de Belgische prijspagina staat geen tarief voor Bancontact aan de terminal. Daarom rekenen we Stripe alleen online uit.")]),
    "bancontact-pro": ("bancontactpro", "Bancontact Pro", "Bancontact Pro: wat kost betalen met een QR-code?",
        "Met Bancontact Pro scant je klant een QR-code met de app Bancontact Pay of de app van zijn bank. Je hebt geen terminal nodig.",
        ["Je klanten betalen via Bancontact of Wero.",
         "Volgens Belfius kan een klant met de app Bancontact Pay tot 1.500 euro per betaling en 2.500 euro per dag betalen.",
         "Je toont de QR-code met een sticker, of maakt ze aan op je smartphone, tablet, pc of kassa.",
         "Je aanvaardt er geen betaalkaarten of kredietkaarten mee. Online kost een betaling volgens KBC 0,20 euro.",
         "Je vraagt de dienst aan via je bank."],
        ["payconiq-voor-handelaars", "terminal-smartphone-of-qr-code", "betalingen-ontvangen-met-je-gsm"],
        [("Wat kost Bancontact Pro?", "0,06 euro per betaling in je zaak en 18 euro per jaar, zonder btw."),
         ("Is Bancontact Pro hetzelfde als Payconiq?", "Veel handelaars kennen de QR-code als Payconiq. Bij de banken heet de dienst voor handelaars vandaag Bancontact Pro."),
         ("Kan ik met Bancontact Pro kaarten aanvaarden?", "Nee. Alleen betalingen met een app, via Bancontact of Wero.")]),
    "axepta": ("axepta", "Axepta BNP Paribas", "Axepta BNP Paribas: betaalterminal via BNP Paribas Fortis",
        "Axepta BNP Paribas is de partner van BNP Paribas Fortis voor betaalterminals. De bank publiceert de formules, maar niet alle tarieven.",
        [], ["offertes-vergelijken-checklist", "betaalterminal-vergelijken", "betalingen-ontvangen-met-je-gsm"],
        [("Wat kost een betaalterminal van Axepta BNP Paribas?", "De formule All-in-One Grow kost 35, 55, 75 of 115 euro per maand, met de huur van de terminal en een transactievolume. Welk volume bij welk bedrag hoort, staat niet op de site."),
         ("Waarom staat Axepta niet in de berekening?", "Omdat de tarieven per betaling niet op de site staan. We schatten niets en tonen de aanbieder daarom zonder bedrag."),
         ("Heeft Axepta een app voor de smartphone?", "Ja, Axepta BNP Paribas Soft. De app is gratis, met een minimumfactuur van 5 euro per maand.")]),
}

# slug: (a, b, channels, title, intro, differences, faq)
VERSUS = {
    "sumup-vs-mypos": ("sumup", "mypos", ["winkel", "online"], "SumUp vs myPOS: welke is goedkoper voor jouw zaak?",
        "SumUp en myPOS lijken op elkaar: je koopt een toestel, er is geen huur en je betaalt per betaling. Het verschil zit in de tarieven en in de formules met abonnement.",
        ["Zonder abonnement rekent SumUp 1,69% en myPOS 1,49%.",
         "Met een abonnement van 19 euro per maand rekenen beide 0,99% op kaarten van particulieren.",
         "Alleen myPOS heeft een formule met een vast bedrag per Bancontact-betaling: Pro, 39 euro per maand en 0,12 euro per betaling.",
         "SumUp publiceert de prijs van zijn toestellen (vanaf 34 euro zonder btw). Bij myPOS staat die niet op de tarievenpagina.",
         "Online rekent SumUp 2,50%. myPOS rekent 1,99% + 0,20 euro zonder abonnement."],
        [("Is SumUp of myPOS goedkoper?", "Met de publieke tarieven komt myPOS in onze voorbeelden even duur of goedkoper uit per maand. Tel bij myPOS wel de prijs van het toestel, die niet op de tarievenpagina staat."),
         ("Hebben SumUp en myPOS een contract?", "Nee. Beide abonnementen zijn volgens de aanbieders opzegbaar."),]),
    "worldline-vs-ccv": ("worldline", "ccv", ["winkel"], "Worldline vs CCV: tarieven en maandkost vergeleken",
        "Worldline en CCV zijn twee klassieke aanbieders: je huurt een terminal en betaalt een vast bedrag per Bancontact-betaling. De details verschillen.",
        ["Huur van een mobiele terminal: 36 euro per maand bij Worldline (Saturn 1000F2), 29,35 euro bij CCV (Compact A77).",
         "Bancontact: 0,13 euro per betaling bij Worldline. Bij CCV 0,240 tot 0,075 euro, naargelang je aantal betalingen per maand.",
         "CCV rekent de eerste 1.000 Bancontact-betalingen tot 5 euro per maand niet aan.",
         "Kredietkaart: 1,40% + 0,10 euro bij Worldline, vanaf 1,25% bij CCV.",
         "Worldline rekent 60 euro per jaar compliancekost. CCV rekent een eenmalige stabiliteitstoeslag van 27,50 euro.",
         "CCV vermeldt een huurcontract van 12 maanden. Bij Worldline staat de looptijd niet op de productpagina."],
        [("Is Worldline of CCV goedkoper?", "In onze voorbeelden komt CCV lager uit, het duidelijkst bij veel kleine bedragen. Vergelijk altijd met je eigen omzet en gemiddelde ticket."),
         ("Wat kost een Bancontact-betaling bij Worldline en bij CCV?", "0,13 euro bij Worldline. Bij CCV tussen 0,240 en 0,075 euro, afhankelijk van je aantal betalingen per maand."),]),
    "mollie-vs-stripe": ("mollie", "stripe", ["online"], "Mollie vs Stripe: wat kost een online betaling in België?",
        "Mollie en Stripe zijn de bekendste betaalproviders voor webshops. Beide rekenen niets per maand en een bedrag per geslaagde betaling.",
        ["Bancontact online: 0,39 euro bij Mollie, 0,35 euro bij Stripe.",
         "Visa en Mastercard van particulieren uit Europa: 1,80% + 0,25 euro bij Mollie. Bij Stripe 1,5% + 0,25 euro voor standaardkaarten; premiumkaarten kosten meer.",
         "Geen van beide rekent een opstartkost of een maandelijkse kost voor online betalingen.",
         "In de zaak: Mollie publiceert een tarief voor Bancontact aan de terminal (1,50%, of 0,15 euro + 0,20% met Pro). Bij Stripe Terminal staat geen Bancontact-tarief op de Belgische prijspagina."],
        [("Is Mollie of Stripe goedkoper?", "Met de publieke standaardtarieven komt Stripe in onze voorbeelden iets lager uit. Het verschil is klein; kijk ook naar de plug-in voor je webshop en de uitbetaling."),
         ("Wat kost Bancontact bij Mollie en bij Stripe?", "0,39 euro per online betaling bij Mollie en 0,35 euro bij Stripe."),]),
}

# slug: (name, title, intro, profile label, omzet, ticket, [(type answer, heading)], tips, related blog, related providers, faq)
SECTORS = {
    "horeca": ("horeca", "Betaalterminal voor horeca: wat kost het per maand?",
        "In een café of restaurant betaalt de klant aan tafel, aan de toog of op het terras. De betaaloplossing moet dus mee kunnen, en liefst samenwerken met je kassa.",
        "een restaurant met 17.500 euro kaartomzet per maand en een gemiddelde rekening van 45 euro", "o4", "t4",
        [("mobiel", "Met een mobiele terminal")],
        ["Kies een mobiel toestel met een eigen simkaart of sterke wifi tot op het terras.",
         "Vraag je kassaleverancier welke terminals hij ondersteunt. Met een koppeling tik je het bedrag maar één keer in.",
         "Serveer je maaltijden, dan heb je vanaf een bepaalde omzet een geregistreerd kassasysteem nodig. Bekijk dat samen met je boekhouder.",
         "Bij grotere bedragen is een vast bedrag per betaling meestal goedkoper dan een percentage.",
         "Een QR-code op tafel of op de rekening kost per betaling het minst, maar aanvaardt geen kaarten."],
        ["geregistreerde-kassa-horeca", "kassa-en-betaalterminal-koppelen", "mobiele-betaalterminal"], ["worldline", "ccv", "viva"],
        [("Welke betaalterminal is geschikt voor horeca?", "Een mobiele terminal die je mee naar de tafel neemt en die met je kassa samenwerkt. Welke aanbieder het goedkoopst is, hangt af van je omzet en je gemiddelde rekening."),
         ("Wat kost een betaalterminal voor een restaurant per maand?", "In ons voorbeeld (17.500 euro kaartomzet, gemiddeld 45 euro) liggen de publieke tarieven tussen ongeveer 84 en 192 euro per maand."),
         ("Moet de terminal gekoppeld zijn aan de kassa?", "Het is niet verplicht, maar het bespaart tijd en fouten. Vraag na welke terminals je kassasysteem ondersteunt.")]),
    "foodtruck": ("foodtruck", "Betaalterminal voor je foodtruck of marktkraam",
        "Met een foodtruck of marktkraam sta je elke dag ergens anders, zonder vaste internetlijn. Je hebt een oplossing nodig die op mobiel internet werkt en weinig kost als je niet rijdt.",
        "een foodtruck met 3.750 euro kaartomzet per maand en een gemiddeld ticket van 10 euro", "o2", "t2",
        [("mobiel", "Met een mobiele terminal of kaartlezer"), ("zonder", "Zonder toestel: smartphone of QR-code")],
        ["Kies een toestel met een eigen simkaart, of een kaartlezer die via je smartphone werkt.",
         "Sta je niet elke week op de baan, dan is een formule zonder vaste kosten voordelig: je betaalt alleen als je verkoopt.",
         "Controleer de batterij: een volledige dag zonder stopcontact moet lukken.",
         "Een QR-sticker aan je toog is een goedkope reserve als de verbinding hapert.",
         "Bij kleine bedragen weegt een vast bedrag per betaling zwaarder door dan een percentage."],
        ["mobiele-betaalterminal", "betaalterminal-zonder-abonnement", "payconiq-voor-handelaars"], ["sumup", "mypos", "bancontact-pro"],
        [("Welke betaalterminal kies ik voor een foodtruck?", "Een mobiele terminal met simkaart of een kaartlezer die met je smartphone werkt, liefst zonder vaste maandelijkse kosten."),
         ("Kan ik op een markt betalingen aannemen zonder terminal?", "Ja, met een app op je smartphone of met een QR-code van Bancontact Pro."),
         ("Wat kost een betaaloplossing voor een foodtruck?", "In ons voorbeeld (3.750 euro kaartomzet, gemiddeld 10 euro) begint het met een terminal of kaartlezer rond 56 euro per maand. Een QR-code alleen kost ongeveer 24 euro.")]),
    "kapper": ("kappers en schoonheidssalons", "Betaalterminal voor kappers en schoonheidssalons",
        "In een kapsalon of schoonheidssalon zijn er weinig betalingen per dag, maar van een hoger bedrag. Dat verandert welke formule het goedkoopst is.",
        "een kapsalon met 7.500 euro kaartomzet per maand en een gemiddeld ticket van 45 euro", "o3", "t4",
        [("mobiel", "Met een mobiele terminal of kaartlezer"), ("zonder", "Zonder toestel: smartphone of QR-code")],
        ["Bij bedragen van 30 euro of meer is een vast bedrag per betaling bijna altijd goedkoper dan een percentage.",
         "Weinig betalingen per dag? Dan kan een app op je smartphone volstaan.",
         "Werk je met meerdere kappers of aan huis, kies dan een mobiel toestel of een app per persoon.",
         "Vraag of je salonsoftware of kassa met de terminal kan samenwerken.",
         "Wil je fooien aannemen via de terminal, vraag dan of het toestel dat ondersteunt."],
        ["vast-bedrag-of-percentage", "betalingen-ontvangen-met-je-gsm", "betaalterminal-vergelijken"], ["viva", "worldline", "mypos"],
        [("Welke betaalterminal is het goedkoopst voor een kapper?", "Bij weinig betalingen van een hoger bedrag meestal een aanbieder met een vast bedrag per betaling en lage vaste kosten."),
         ("Kan een kapper betalingen aannemen met een smartphone?", "Ja. Met een app zoals Worldline Tap on Mobile houdt de klant zijn kaart tegen je telefoon."),
         ("Wat kost een betaalterminal voor een kapsalon per maand?", "In ons voorbeeld (7.500 euro kaartomzet, gemiddeld 45 euro) liggen de publieke tarieven met een terminal tussen ongeveer 39 en 93 euro per maand.")]),
    "vzw": ("vzw's en verenigingen", "Betaaloplossing voor een vzw of vereniging",
        "Een vzw of vereniging ontvangt vaak maar af en toe betalingen: op een eetfestijn, aan de kantine of voor lidgeld. Een oplossing zonder vaste kosten ligt dan voor de hand.",
        "een vereniging met 1.500 euro elektronische betalingen per maand en een gemiddeld bedrag van 10 euro", "o1", "t2",
        [("zonder", "Zonder toestel: smartphone of QR-code"), ("mobiel", "Met een kaartlezer of mobiele terminal")],
        ["Kies een formule zonder abonnement. In maanden zonder activiteit betaal je dan niets of bijna niets.",
         "Een QR-code is de goedkoopste oplossing per betaling en vraagt geen toestel. Niet iedereen heeft wel een betaalapp.",
         "Voor een evenement kan een kaartlezer die met een smartphone werkt volstaan.",
         "Spreek af wie het toestel beheert en op welke rekening het geld komt.",
         "Vraag je bank welke oplossingen ze voor verenigingen aanbiedt."],
        ["payconiq-voor-handelaars", "betaalterminal-zonder-abonnement", "terminal-smartphone-of-qr-code"], ["bancontact-pro", "sumup", "mypos"],
        [("Wat is de goedkoopste betaaloplossing voor een vzw?", "Per betaling is dat een QR-code van Bancontact Pro: 0,06 euro per betaling en 18 euro per jaar. Wil je ook kaarten aanvaarden, kies dan een kaartlezer zonder abonnement."),
         ("Heeft een vereniging een betaalterminal nodig?", "Niet altijd. Een QR-code of een app op een smartphone kan volstaan voor af en toe een betaling."),
         ("Kan een vzw een betaalterminal zonder abonnement nemen?", "Ja. Formules zoals SumUp Betaal naar gebruik en myPOS One hebben geen maandelijkse kost.")]),
}

# ---------------------------------------------------------------- helpers


def esc(s):
    return html.escape(str(s))


def eur(n, dec=2):
    s = f"{n:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "€ " + s


def rate(n):
    return eur(n, 3 if round(n * 1000) % 10 else 2)


def pct(n):
    return f"{n * 100:.2f}".replace(".", ",") + "%"


def fee(f):
    """Describe a debit or credit fee from the config."""
    if f.get("tiers"):
        t = f["tiers"]
        return f"{rate(t[0]['amount'])} tot {rate(t[-1]['amount'])}, naargelang het aantal betalingen"
    parts = []
    if f.get("pct"):
        parts.append(pct(f["pct"]))
    if f.get("fixed"):
        parts.append(rate(f["fixed"]))
    return " + ".join(parts) if parts else "niet van toepassing"


def plan_table(provider, channel):
    plans = [p for p in provider.get("plans", []) if p.get("channel", "winkel") == channel]
    if not plans:
        return ""
    d, c = ("Bancontact of debetkaart", "Kredietkaart") if channel == "winkel" else ("Bancontact", "Visa of Mastercard")
    rows = ""
    for p in plans:
        monthly = sum(m["amount"] for m in p.get("monthly", []))
        credit = "niet aanvaard" if p.get("debitOnly") else fee(p["credit"])
        if p.get("oneOff") is None:
            once = "niet op de tarievenpagina"
        elif not p["oneOff"]:
            once = "geen"
        else:
            once = eur(sum(o["amount"] for o in p["oneOff"]))
        cells = f"<td>{esc(p['label'])}</td><td>{eur(monthly) if monthly else 'geen'}</td><td>{fee(p['debit'])}</td><td>{credit}</td>"
        if channel == "winkel":
            cells += f"<td>{once}</td>"
        rows += f"<tr>{cells}</tr>\n"
    extra = "<th>Eenmalig</th>" if channel == "winkel" else ""
    return f'<table>\n<tr><th>Formule</th><th>Vast per maand</th><th>{d}</th><th>{c}</th>{extra}</tr>\n{rows}</table>\n'


def plan_notes(provider, channel):
    """Notes of the plans. A note shared by every plan is shown once; the others get the plan name in front."""
    plans = [p for p in provider.get("plans", []) if p.get("channel", "winkel") == channel]
    texts = []
    for p in plans:
        mine = [f"Eenmalig: {o['label']}, {eur(o['amount'])}." for o in (p.get("oneOff") or [])] + list(p.get("notes", []))
        texts.append(mine)
    shared = [n for n in texts[0] if all(n in t for t in texts)] if texts else []
    out = []
    for p, mine in zip(plans, texts):
        for n in mine:
            if n not in shared:
                out.append(f"<li><strong>{esc(p['label'])}:</strong> {esc(n)}</li>" if len(plans) > 1 else f"<li>{esc(n)}</li>")
    out += [f"<li>{esc(n)}</li>" for n in shared]
    return "<ul>" + "".join(out) + "</ul>\n" if out else ""


def sources(provider):
    links = "; ".join(f'<a href="{s["url"]}" rel="noopener">{esc(s["label"])}</a>' for s in provider["sources"])
    return f'<p class="source">Bron: {links}. Tarieven nagekeken op {CHECKED}. De bedragen per maand zijn schattingen op basis van deze tarieven, geen offerte. De vermelde bedrijven zijn geen partner van deze site en hebben de teksten niet bevestigd.</p>\n'


def assumptions(channels):
    t = []
    if "winkel" in channels:
        t.append("in de zaak 90% van de betalingen met Bancontact of debetkaart en 10% met een kredietkaart van een particulier")
    if "online" in channels:
        t.append("online 70% Bancontact en 30% Visa of Mastercard")
    return ('<p class="source">Zo rekenden we: ' + "; ".join(t) + ". Per aanbieder telt de goedkoopste formule. "
            "Eenmalige kosten, tijdelijke acties en btw zitten niet in de bedragen. "
            '<a href="../index.html#quiz">Reken het uit met je eigen cijfers</a>.</p>\n')


def closing():
    return f"""<aside class="closing">
  <h2>Wat kost het voor jouw zaak?</h2>
  <p>Enkele korte vragen. Je ziet per aanbieder de geschatte maandkost, met de berekening erbij.</p>
  <a class="btn primary" href="../index.html#quiz">{CTA_LABEL}</a>
</aside>
"""


def related(blog_slugs, extra=()):
    lis = "".join(f'<li><a href="{href}">{esc(label)}</a></li>' for label, href in extra)
    lis += "".join(f'<li><a href="../blog/{s}.html">{esc(TITLES[s])}</a></li>' for s in blog_slugs)
    return f'<section class="related"><h2>Lees ook</h2>\n<ul>{lis}</ul></section>\n'


def page(folder, slug, title, description, active, crumbs, body, faqs):
    path = f"{folder}/{slug}.html"
    ld = [breadcrumbs([("Home", "")] + crumbs + [(title, path)]), faq_ld(faqs)]
    out = (head(title + " | " + BRAND, description, "../", active, path=path, jsonld=ld)
           + '<article class="post wide">\n' + body.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
           + faq_html(faqs) + "</article>\n" + closing() + foot("../"))
    (ROOT / folder).mkdir(exist_ok=True)
    (ROOT / path).write_text(out, encoding="utf-8")


# ---------------------------------------------------------------- data


def load():
    scen = [store(o, t) for _, o, t in STORE] + [web(o, t) for _, o, t in WEB]
    scen += [store(o, t, "mobiel") for _, o, t in STORE]
    keys = [("s", i) for i in range(len(STORE))] + [("w", i) for i in range(len(WEB))] + [("m", i) for i in range(len(STORE))]
    for slug, s in SECTORS.items():
        for typ, _ in s[6]:
            scen.append(store(s[4], s[5], typ))
            keys.append((slug, typ))
    raw = subprocess.run(["node", str(ROOT / "tools/export_data.js"), json.dumps(scen)], capture_output=True, text=True, check=True).stdout
    data = json.loads(raw)
    return {p["id"]: p for p in data["providers"]}, dict(zip(keys, data["results"]))


def cheapest(result, pid, need_fit=False):
    rows = [r for r in result["rows"] if r["id"] == pid and (r["fits"] or not need_fit)]
    return rows[0] if rows else None


# ---------------------------------------------------------------- builders


def build_providers(cfg, res):
    cards = {}
    for c in TERMINALS + SOFT + ONLINE:
        slug = PROVIDER_SLUGS.get(c[0])
        if slug:
            cards.setdefault(slug, []).append(c)
    versus_of = {}
    for vslug, v in VERSUS.items():
        for pid in (v[0], v[1]):
            versus_of.setdefault(pid, []).append((v[3], f"../vergelijk/{vslug}.html"))

    for slug, (pid, name, title, intro, facts, blog, faqs) in PROVIDERS.items():
        p = cfg[pid]
        body = f'<p class="back"><a href="../betaalterminals.html">Alle aanbieders</a></p>\n<h1>{esc(title)}</h1>\n<p class="intro">{esc(intro)}</p>\n'
        for channel, label in (("winkel", "in de zaak"), ("online", "online")):
            table = plan_table(p, channel)
            if table:
                body += f"<h2>Tarieven van {esc(name)} {label}</h2>\n" + table + plan_notes(p, channel)
            if (p.get("onRequest") or {}).get(channel):
                body += f"<h2>{esc(name)} {label}: prijs op aanvraag</h2>\n<p>{esc(p['onRequest'][channel])}</p>\n"
        points = []
        for c in cards.get(slug, []):
            for pt in c[3]:
                if pt not in points:
                    points.append(pt)
        if facts or points:
            body += f"<h2>Goed om te weten</h2>\n<ul>" + "".join(f"<li>{esc(x)}</li>" for x in (facts or points)) + "</ul>\n"

        channels = []
        for channel, scen, key, head_ in (("winkel", STORE, "s", "in de zaak"), ("online", WEB, "w", "online")):
            plans = [pl for pl in p.get("plans", []) if pl.get("channel", "winkel") == channel]
            if not plans:
                continue
            channels.append(channel)
            body += f"<h2>Onze berekening: wat kost {esc(name)} {head_} per maand?</h2>\n"
            ths = "".join(f"<th>{esc(pl['label'])}</th>" for pl in plans)
            rows = ""
            for i, (label, _, _) in enumerate(scen):
                r = res[(key, i)]
                costs = {x["planId"]: x["monthly"] for x in r["plans"][pid]}
                low = min(costs.values())
                tds = "".join(f"<td>{'<strong>' if costs[pl['id']] == low else ''}{eur(costs[pl['id']])}{'</strong>' if costs[pl['id']] == low else ''}</td>" for pl in plans)
                best = [x for x in r["rows"] if x["fits"]][0]
                other = "deze aanbieder" if best["id"] == pid else f"{esc(best['name'])} ({esc(best['plan'])}), {eur(best['monthly'])}"
                rows += f"<tr><td>{esc(label)}</td>{tds}<td>{other}</td></tr>\n"
            body += f"<table>\n<tr><th>Voorbeeld</th>{ths}<th>Goedkoopste terminal of app in de rekentool</th></tr>\n{rows}</table>\n"
        if channels:
            note = " De QR-code telt alleen mee als goedkoopste wanneer je in de rekentool voor 'zonder toestel' kiest, omdat je er geen kaarten mee aanvaardt." if "winkel" in channels and pid != "bancontactpro" else ""
            body += f"<p>Het vetgedrukte bedrag is de goedkoopste formule van {esc(name)} voor dat voorbeeld.{note}</p>\n" + assumptions(channels)
        body += sources(p)
        body += related(blog, versus_of.get(pid, []))
        desc = f"{name}: de tarieven van de eigen site en wat dat per maand kost in vier voorbeelden. Nagekeken op {CHECKED}."
        page("aanbieders", slug, title, desc, "term", [("Betaalterminals", "betaalterminals.html")], body, faqs)
    print(f"Built {len(PROVIDERS)} provider pages in aanbieders/")


def build_versus(cfg, res):
    slug_of = {v[0]: k for k, v in PROVIDERS.items()}
    for slug, (a, b, channels, title, intro, diffs, faqs) in VERSUS.items():
        pa, pb = cfg[a], cfg[b]
        body = f'<p class="back"><a href="../betaalterminals.html">Alle aanbieders</a></p>\n<h1>{esc(title)}</h1>\n<p class="intro">{esc(intro)}</p>\n'
        body += "<h2>De verschillen in het kort</h2>\n<ul>" + "".join(f"<li>{esc(d)}</li>" for d in diffs) + "</ul>\n"
        for channel, scen, key, label in (("winkel", STORE, "m", "in de zaak, met een mobiele terminal"), ("online", WEB, "w", "online")):
            if channel not in channels:
                continue
            body += f"<h2>Wat kosten ze per maand {label}?</h2>\n"
            rows, wins = "", {a: 0, b: 0}
            for i, (lab, _, _) in enumerate(scen):
                r = res[(key, i)]
                ra, rb = cheapest(r, a), cheapest(r, b)
                diff = round(abs(ra["monthly"] - rb["monthly"]), 2)
                if diff < 0.005:
                    verdict = "gelijk"
                else:
                    w = ra if ra["monthly"] < rb["monthly"] else rb
                    wins[w["id"]] += 1
                    verdict = f"{esc(w['name'])} is {eur(diff)} goedkoper"
                cell = lambda x: f"{eur(x['monthly'])}<br><small>{esc(x['plan'])}</small>"
                rows += f"<tr><td>{esc(lab)}</td><td>{cell(ra)}</td><td>{cell(rb)}</td><td>{verdict}</td></tr>\n"
            body += f"<table>\n<tr><th>Voorbeeld</th><th>{esc(pa['name'])}</th><th>{esc(pb['name'])}</th><th>Verschil per maand</th></tr>\n{rows}</table>\n"
            for prov in (pa, pb):
                body += f"<h3>Tarieven van {esc(prov['name'])}</h3>\n" + plan_table(prov, channel)
        body += assumptions(channels)
        for prov in (pa, pb):
            body += sources(prov)
        extra = [(PROVIDERS[slug_of[x]][2], f"../aanbieders/{slug_of[x]}.html") for x in (a, b)]
        blog = list(dict.fromkeys(PROVIDERS[slug_of[a]][5][:2] + PROVIDERS[slug_of[b]][5][:1]))
        body += related(blog, extra)
        desc = f"{pa['name']} en {pb['name']} naast elkaar: de publieke tarieven en de maandkost in enkele voorbeelden. Nagekeken op {CHECKED}."
        page("vergelijk", slug, title, desc, "term", [], body, faqs)
    print(f"Built {len(VERSUS)} versus pages in vergelijk/")


def build_sectors(cfg, res):
    for slug, (name, title, intro, profile, omzet, ticket, types, tips, blog, provs, faqs) in SECTORS.items():
        body = f"<h1>{esc(title)}</h1>\n<p class=\"intro\">{esc(intro)}</p>\n"
        body += "<h2>Waar let je op?</h2>\n<ul>" + "".join(f"<li>{esc(t)}</li>" for t in tips) + "</ul>\n"
        body += f"<h2>Een voorbeeld: wat kost het per maand?</h2>\n<p>We rekenden het uit voor {esc(profile)}. Dat is een voorbeeld, geen gemiddelde van de sector. Jouw cijfers geven een andere volgorde.</p>\n"
        for typ, heading in types:
            r = res[(slug, typ)]
            rows = "".join(
                f"<tr><td>{i + 1}</td><td>{esc(x['name'])}</td><td>{esc(x['plan'])}</td><td>{eur(x['monthly'])}</td></tr>\n"
                for i, x in enumerate([x for x in r["rows"] if x["fits"]]))
            body += f"<h3>{esc(heading)}</h3>\n<table>\n<tr><th></th><th>Aanbieder</th><th>Formule</th><th>Geschat per maand</th></tr>\n{rows}</table>\n"
        if any(t == "zonder" for t, _ in types):
            body += "<p>De QR-code van Bancontact Pro is gerekend alsof alle klanten ermee betalen. Kaarten aanvaard je er niet mee. Bij Viva.com staat het toestel niet op de tarievenpagina.</p>\n"
        body += assumptions(["winkel"])
        body += f'<p class="source">Tarieven nagekeken op {CHECKED}, op de sites van de aanbieders. De bronnen staan op de pagina van elke aanbieder. De vermelde bedrijven zijn geen partner van deze site.</p>\n'
        extra = [(PROVIDERS[p][2], f"../aanbieders/{p}.html") for p in provs]
        body += related(blog, extra)
        desc = f"Betaaloplossing voor {name}: waar je op let en wat het per maand kost in een voorbeeld, met de publieke tarieven van {CHECKED}."
        page("sectoren", slug, title, desc, "term", [], body, faqs)
    print(f"Built {len(SECTORS)} sector pages in sectoren/")


def build_sitemap():
    urls = []
    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith(".") or "/." in rel:
            continue
        rel = "" if rel == "index.html" else rel[:-10] if rel.endswith("/index.html") else rel
        urls.append(rel)
    urls.sort(key=lambda u: (u.count("/"), u))
    body = "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    print(f"Wrote sitemap.xml ({len(urls)} URLs) and robots.txt")


if __name__ == "__main__":
    config, results = load()
    build_providers(config, results)
    build_versus(config, results)
    build_sectors(config, results)
    build_sitemap()
