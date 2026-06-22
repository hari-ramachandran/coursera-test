#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                HRFlowable)
from reportlab.lib.enums import TA_CENTER

OUT = "/home/user/coursera-test/Summer_2026_Trip_Itinerary.pdf"

NAVY = colors.HexColor("#1f3a5f")
TEAL = colors.HexColor("#2a9d8f")
SAND = colors.HexColor("#f4f1ea")
LIGHT = colors.HexColor("#eef3f6")
GREY = colors.HexColor("#666666")

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=styles["Title"], textColor=NAVY, fontSize=24, leading=28, spaceAfter=2)
SUB = ParagraphStyle("SUB", parent=styles["Normal"], textColor=TEAL, fontSize=12, leading=15,
                     alignment=TA_CENTER, spaceAfter=2)
META = ParagraphStyle("META", parent=styles["Normal"], textColor=GREY, fontSize=9.5, leading=13,
                      alignment=TA_CENTER)
H2 = ParagraphStyle("H2", parent=styles["Heading2"], textColor=NAVY, fontSize=14, leading=17,
                    spaceBefore=14, spaceAfter=6)
BODY = ParagraphStyle("BODY", parent=styles["Normal"], fontSize=10, leading=14)
SMALL = ParagraphStyle("SMALL", parent=styles["Normal"], fontSize=8.5, leading=11, textColor=GREY)
DAYTITLE = ParagraphStyle("DAYTITLE", parent=styles["Normal"], fontSize=10.5, leading=13,
                          textColor=NAVY, fontName="Helvetica-Bold")
DAYBODY = ParagraphStyle("DAYBODY", parent=styles["Normal"], fontSize=9.5, leading=13)

elems = []

# ---------- Header ----------
elems.append(Paragraph("Summer 2026 Holiday", H1))
elems.append(Paragraph("Singapore &bull; Lombok", SUB))
elems.append(Paragraph("23 July &ndash; 1 August 2026  |  Group of 7", META))
elems.append(Spacer(1, 6))
elems.append(HRFlowable(width="100%", thickness=1.2, color=TEAL))
elems.append(Spacer(1, 8))

# ---------- Travellers ----------
elems.append(Paragraph("Travellers", H2))
trav = [
    ["Room", "Guests"],
    ["Room 1", "Hari, Valentina, Akaash"],
    ["Room 2", "Andrea, Clemente"],
    ["Room 3", "Anna Lisa, Enrico"],
]
t = Table(trav, colWidths=[35*mm, 130*mm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT]),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#cccccc")),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LEFTPADDING", (0,0), (-1,-1), 8),
]))
elems.append(t)

# ---------- Day by day ----------
elems.append(Paragraph("Day-by-Day Itinerary", H2))

days = [
    ("23 Jul", "Singapore", "Arrival & overnight in Singapore. Own accommodation. Gather the group, finalise dive gear and travel documents."),
    ("24 Jul", "Singapore", "Full day in Singapore. Relax / explore before the island leg."),
    ("25 Jul", "Lombok &mdash; Oberoi Beach Club", "Fly to Lombok, check in to The Oberoi. <b>Diving begins</b> &mdash; 2&times; dives/day. Divers: Enrico, Hari, Vali, Akaash. Andrea starts Advanced Open Water; Clemente starts Junior Open Water."),
    ("26 Jul", "Lombok &mdash; Oberoi Beach Club", "Diving 2&times;/day. Beach & resort."),
    ("27 Jul", "Lombok &mdash; Oberoi Beach Club", "Diving 2&times;/day."),
    ("28 Jul", "Lombok &mdash; Oberoi Beach Club", "Diving 2&times;/day."),
    ("29 Jul", "Lombok &mdash; Oberoi Beach Club", "Diving 2&times;/day."),
    ("30 Jul", "Lombok &mdash; Oberoi Beach Club", "Diving 2&times;/day."),
    ("31 Jul", "Lombok &mdash; Oberoi Beach Club", "Final dives. Last night at the Oberoi (7 nights total)."),
    ("1 Aug", "Singapore", "Depart Lombok and fly back to Singapore. Trip ends / onward departures."),
]
rows = [[Paragraph("<b>Date</b>", DAYBODY), Paragraph("<b>Location</b>", DAYBODY), Paragraph("<b>Plan</b>", DAYBODY)]]
for d, loc, desc in days:
    rows.append([Paragraph(d, DAYTITLE), Paragraph(loc, DAYBODY), Paragraph(desc, DAYBODY)])

dt = Table(rows, colWidths=[18*mm, 45*mm, 102*mm], repeatRows=1)
dt.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), TEAL),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, SAND]),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#d8d2c4")),
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LEFTPADDING", (0,0), (-1,-1), 7),
    ("RIGHTPADDING", (0,0), (-1,-1), 7),
]))
elems.append(dt)

# ---------- About the Oberoi ----------
elems.append(Paragraph("About The Oberoi Beach Resort, Lombok", H2))
elems.append(Paragraph(
    "Set on the beachfront at <b>Medana Bay, North Lombok</b>, the resort spreads across roughly "
    "<b>24 acres</b> of landscaped tropical gardens looking directly out to the <b>Gili Islands</b>. "
    "Accommodation is <b>50 thatched-roof villas and pavilions</b> (20 walled-garden villas, many with "
    "private pools, plus 30 terrace pavilions) with polished teak floors and four-poster beds.", BODY))
elems.append(Spacer(1, 4))
elems.append(Paragraph(
    "Facilities include a <b>40-metre beachfront pool</b>, the open-air <b>Oberoi Spa</b>, and three "
    "dining venues &mdash; <b>Lumbung Restaurant</b>, <b>Sunbird Caf&eacute;</b> and <b>Tokek Bar</b>. "
    "The <b>Beach Club</b> offers complimentary snorkelling, sea kayaking and paddle-boarding, and there "
    "is an on-site <b>PADI-certified dive centre</b> with direct access to the Gili dive sites.", BODY))

# ---------- Accommodation ----------
elems.append(Paragraph("Accommodation", H2))
elems.append(Paragraph(
    "<b>The Oberoi Beach Club, Lombok</b> &mdash; 25&ndash;31 July 2026 (7 nights). "
    "Rate Rp7,500,000 / room / night (room only; dinner not included). Three rooms.", BODY))
elems.append(Spacer(1, 6))
acc = [
    ["Room", "IDR", "SGD", "EUR"],
    ["Room 1 – Hari / Valentina / Akaash", "Rp52,500,000", "$3,800", "€2,573"],
    ["Room 2 – Andrea + Clemente", "Rp52,500,000", "$3,800", "€2,573"],
    ["Room 3 – Anna Lisa + Enrico", "Rp52,500,000", "$3,800", "€2,573"],
    ["Total (3 rooms)", "Rp157,500,000", "$11,400", "€7,719"],
]
at = Table(acc, colWidths=[78*mm, 32*mm, 27*mm, 28*mm])
at.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-2), [colors.white, LIGHT]),
    ("BACKGROUND", (0,-1), (-1,-1), colors.HexColor("#dfeae3")),
    ("FONTNAME", (0,-1), (-1,-1), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#cccccc")),
    ("ALIGN", (1,0), (-1,-1), "RIGHT"),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LEFTPADDING", (0,0), (-1,-1), 7),
    ("RIGHTPADDING", (0,0), (-1,-1), 7),
]))
elems.append(at)
elems.append(Spacer(1, 4))
elems.append(Paragraph("Who pays: Hari &rarr; $3,800 (SGD) &bull; Anna Lisa &rarr; &euro;2,573 &bull; Andrea &rarr; &euro;2,573. "
                       "Plus &lsquo;Aura&rsquo; (10 days): Rp32,333,333 &asymp; &euro;1,586.", SMALL))

# ---------- Diving ----------
elems.append(Paragraph("Diving (Oberoi, Lombok)", H2))
elems.append(Paragraph(
    "Two dives per day, 25&ndash;31 July 2026. Boat / 2&times;-dive charge Rp1,500,000. "
    "Core divers: Enrico, Hari, Vali, Akaash.", BODY))
elems.append(Spacer(1, 6))
dive = [
    ["Course / Item", "Who", "IDR", "EUR", "SGD"],
    ["Advanced Open Water", "Andrea", "Rp5,500,000", "€270", "$398.13"],
    ["Junior Open Water", "Clemente", "Rp7,000,000", "€343", "$506.71"],
    ["Open Water Dives (2×/day)", "All", "Rp1,500,000", "€74", "$108.58"],
]
dvt = Table(dive, colWidths=[58*mm, 30*mm, 30*mm, 22*mm, 25*mm])
dvt.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), TEAL),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, SAND]),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#d8d2c4")),
    ("ALIGN", (2,0), (-1,-1), "RIGHT"),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LEFTPADDING", (0,0), (-1,-1), 7),
    ("RIGHTPADDING", (0,0), (-1,-1), 7),
]))
elems.append(dvt)

# ---------- Gili dive sites ----------
elems.append(Paragraph("Diving Around the Gili Islands", H2))
elems.append(Paragraph(
    "The Gili Islands (Trawangan, Meno, Air) sit a short boat ride from Medana Bay and offer easy, "
    "current-friendly diving for all levels. Best season is <b>April&ndash;October</b>; water is a warm "
    "<b>26&ndash;30&deg;C</b>. Sites can be run from the Oberoi&rsquo;s own dive centre or with Gili-based "
    "operators.", BODY))
elems.append(Spacer(1, 6))
sites = [
    ["Dive Site", "Where", "Depth", "Highlights"],
    ["Shark Point (Shark Reef)", "NW Gili Trawangan", "5&ndash;50 m+", "White-tip & black-tip sharks, schooling jackfish, turtles, deep drop-off"],
    ["Manta Point", "S Gili Trawangan", "~5&ndash;18 m", "Manta & eagle rays (wet season), staghorn coral, turtles; beginner-friendly"],
    ["Turtle Heaven", "NE Gili Meno", "10&ndash;30 m", "Pinnacle with hard & soft coral; Hawksbill and Green turtles"],
    ["Meno Wall / Simon&rsquo;s Reef", "N Gili Meno", "3&ndash;18 m", "Sloping reef, macro life (shrimp, crabs), great visibility"],
    ["Hans Reef", "NE Gili Air", "3&ndash;22 m", "Macro paradise &mdash; frogfish, seahorses, ghost pipefish, nudibranchs"],
    ["Halik Reef", "E Gili Trawangan", "5&ndash;28 m", "Drift dive, turtles, reef sharks, schooling fish"],
]
srows = [[Paragraph(f"<b>{c}</b>", DAYBODY) for c in sites[0]]]
for r in sites[1:]:
    srows.append([Paragraph(r[0], DAYBODY), Paragraph(r[1], DAYBODY),
                  Paragraph(r[2], DAYBODY), Paragraph(r[3], DAYBODY)])
st = Table(srows, colWidths=[40*mm, 30*mm, 20*mm, 75*mm], repeatRows=1)
st.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), TEAL),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, SAND]),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#d8d2c4")),
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LEFTPADDING", (0,0), (-1,-1), 7),
    ("RIGHTPADDING", (0,0), (-1,-1), 7),
]))
elems.append(st)
elems.append(Spacer(1, 5))
elems.append(Paragraph(
    "<b>Dive centres:</b> easiest is the <b>Oberoi&rsquo;s on-site PADI dive centre</b> (boat dives "
    "straight to the Gilis). Established Gili operators for day trips / courses include "
    "<b>Manta Dive</b> and <b>Trawangan Dive</b> (Gili Trawangan), <b>Oceans 5</b> (Gili Air) and "
    "<b>Divine Divers</b> (Gili Meno). Andrea&rsquo;s Advanced Open Water and Clemente&rsquo;s Junior "
    "Open Water can be completed across these sites during the Lombok stay.", SMALL))

elems.append(Spacer(1, 14))
elems.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#cccccc")))
elems.append(Spacer(1, 4))
elems.append(Paragraph(
    "Generated from &lsquo;Summer 2026 Holiday Budget&rsquo;. Currency conversions are indicative "
    "(approx. Rp7,250/SGD, Rp20,400/EUR) and will vary with live rates. Verify hotel, dive and "
    "transfer bookings before travel.", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=18*mm, rightMargin=18*mm,
                        topMargin=16*mm, bottomMargin=16*mm,
                        title="Summer 2026 Trip Itinerary")
doc.build(elems)
print("WROTE", OUT)
