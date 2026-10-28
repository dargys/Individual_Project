# Projekt: Identifiering av avvikande kommunala utgifter i Sverige

## Projektöversikt

Projektets syfte är att utveckla ett datadrivet beslutsstödsverktyg som hjälper kommunala ekonomianalytiker att identifiera och undersöka avvikande utgiftsmönster i svenska kommuner.

Genom att kombinera ekonomisk och demografisk statistik ska verktyget möjliggöra jämförelser mellan kommuner samt analyser av hur kommunala utgifter förändras över tid.

Resultaten ska presenteras i en interaktiv applikation med geografiska visualiseringar, historiska trender och förklaringar av identifierade avvikelser.

Projektet genomförs enligt **CRISP-DM (Cross-Industry Standard Process for Data Mining)**.

---

# 1. Verksamhetsförståelse (Business Understanding)

## 1.1 Målgrupp

Den primära målgruppen är **kommunala ekonomianalytiker**.

Dessa arbetar med ekonomisk uppföljning, budgetanalys och jämförelser av kommunala verksamhetskostnader.

Verktyget ska hjälpa målgruppen att:

- Jämföra utgiftsmönster mellan svenska kommuner.
- Undersöka hur kommunala utgifter förändras över tid.
- Identifiera statistiskt avvikande utgiftsmönster.
- Få bättre underlag för vidare ekonomisk analys.

## 1.2 Verksamhetsmål

Projektets huvudsakliga mål är att utveckla ett datadrivet beslutsstödsverktyg som hjälper svenska kommunala ekonomianalytiker att identifiera, jämföra och undersöka avvikande utgiftsmönster.

Applikationen ska stödja två huvudsakliga analysområden:

**1. Jämförelser mellan kommuner**

Möjliggöra jämförelser av kommunala utgifter inom olika verksamhetsområden, med hänsyn till relevanta demografiska och strukturella skillnader mellan kommunerna.

**2. Historisk utgiftsanalys**

Möjliggöra analys av kommunernas utgiftsutveckling över flera år för att identifiera större förändringar och avvikelser från historiska mönster.

Syftet är att stödja ekonomisk uppföljning och hjälpa analytiker att prioritera områden som kan behöva undersökas närmare.

Verktyget ska inte avgöra om en kommuns utgifter är ineffektiva, olämpliga eller ett resultat av ekonomiska oegentligheter. Identifierade avvikelser ska betraktas som statistiska indikationer som kräver vidare analys.

## 1.3 Framgångskriterier (preliminära)

Projektets framgång ska bedömas utifrån verktygets förmåga att stödja kommunala ekonomianalytiker i deras arbete.

Följande framgångskriterier föreslås:

**1. Identifiering av avvikande utgiftsmönster**

Applikationen ska göra det möjligt att identifiera kommuner med statistiskt ovanliga utgiftsmönster inom utvalda verksamhetsområden.

**2. Meningsfulla kommunjämförelser**

Applikationen ska stödja jämförelser mellan kommuner och presentera relevant demografisk och strukturell information för att underlätta rättvisande analyser.

**3. Historisk analys**

Applikationen ska göra det möjligt att undersöka utgiftsutvecklingen över tid och identifiera betydande förändringar eller avvikelser.

**4. Begripliga och transparenta resultat**

Applikationen ska presentera resultaten på ett begripligt sätt med relevanta nyckeltal, jämförelsevärden, historiska uppgifter och tydliga datakällor.

Framgångskriterierna ska senare utvärderas genom att kontrollera om användaren kan genomföra dessa analysuppgifter med hjälp av applikationen.

---

## 1.4 Preliminära datakällor

Projektet planeras använda offentlig svensk statistik från följande källor:

| Datakälla | Användningsområde | Länk |
|---|---|---|
| Kolada API | Kommunal ekonomi, verksamhetskostnader och nyckeltal | https://api.kolada.se/v3/docs |
| Statistiska centralbyrån (SCB) | Demografisk och ekonomisk statistik | https://api.scb.se/ |
| Lantmäteriet | Geografiska kommungränser för kartvisualisering | https://www.lantmateriet.se/ |

De geografiska uppgifterna kan exempelvis behandlas i GeoPackage-format och användas som GeoJSON vid kartvisualisering.

Datakällornas innehåll, tillgänglighet, kvalitet och historiska täckning ska undersökas närmare under CRISP-DM:s fas för dataförståelse.

## 1.5 Tekniskt tillvägagångssätt

Projektet kommer att använda Python för databehandling, analys och maskininlärning.

En interaktiv applikation planeras för att visualisera resultat genom bland annat kommunkartor och historiska diagram.

**Val av maskininlärningsmodell är ännu inte fastställt.** Olika metoder för avvikelsedetektering ska undersökas efter att datamaterialets struktur, kvalitet och omfattning har analyserats.

Det ursprungliga projektförslaget innehåller en autoencoder, men det slutliga metodvalet behöver bedömas utifrån datan och kursens krav.

---

# Projektstatus

**CRISP-DM fas 1 – Verksamhetsförståelse**

- [x] Identifiera målgrupp
- [x] Definiera verksamhetsmål
- [ ] Fastställa framgångskriterier
- [ ] Genomföra nulägesanalys och identifiera projektets förutsättningar
- [ ] Definiera databrytningsmål och projektplan

**Nästa steg:** Fastställa framgångskriterierna och genomföra en nulägesanalys innan projektet går vidare till fas 2 – Dataförståelse.