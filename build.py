"""Genera index.html (ES) y en/index.html (EN) desde un único texto.
Uso: python3 build.py   ·   Edita los textos en ES / EN y vuelve a ejecutar."""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
SIGNUP = "https://pabloral.com/reserva-ttc/"
CONTACT = "https://pabloral.com/contacto/"
SITE = "https://tignestrainingcamp.com"

ES = dict(
    lang="es", other="/en", other_label="EN", path="/",
    title="Tignes Training Camp · Camp de esquí de montaña en noviembre",
    desc="Una semana entrenando esquí de montaña en Tignes en noviembre, antes de que abra la estación. Semana de competición y semana de ski touring, grupos de 6 a 8 personas.",
    nav=[("#semanas", "Semanas"), ("#incluye", "Qué incluye"), ("#programa", "Programa"), ("#equipo", "Equipo"), ("#faq", "Preguntas")],
    cta="Reserva tu plaza",
    lake="Lac de Tignes · 2.100 m", motte="Grande Motte · 3.656 m",
    h1="Esquía antes que <span>nadie</span>",
    lead="Una semana en Tignes en noviembre, en las semanas previas a la apertura de la estación: técnica, test incremental, vídeo y fuerza, con un equipo que entrena a deportistas de Copa del Mundo.",
    cta2="Ver las dos semanas",
    facts=[("2", "semanas en noviembre"), ("6-8", "plazas por semana"), ("6", "noches en chalet junto al lago"), ("2021", "primera edición")],
    weeks_h="Dos semanas, dos objetivos",
    weeks_p="Elige la semana que encaja con tu nivel. Las dos comparten casa, cocina y equipo; cambian el ritmo y el foco.",
    weeks=[
        dict(dark=True, tag="Semana 1 · Skimo Racing Week", date="6 – 13 nov 2027",
             items=["Para quien compite o quiere empezar a hacerlo", "Hábito de entrenar 5-6 días a la semana", "Material de competición: bota, esquí y fijación por debajo de 2 kg", "Test incremental e informe de rendimiento", "Idioma del grupo: inglés"]),
        dict(dark=False, tag="Semana 2 · Ski Touring Week", date="14 – 21 nov 2027",
             items=["Para esquiadores de montaña con experiencia previa", "Rendimiento físico y eficiencia con los esquís", "Técnica de subida, vueltas maría, transiciones y bajada", "Excursión de cierre por el entorno de Tignes", "Idioma del grupo: español"]),
    ],
    week_btn="Quiero esta semana",
    inc_h="Qué incluye",
    inc=[
        ("Alojamiento", "Seis noches en un chalet a orillas del lago de Tignes, en habitaciones compartidas con otros participantes."),
        ("Todas las comidas", "Cocinero en casa y menús ajustados por un nutricionista. Opción vegetariana o vegana, y adaptación a alergias e intolerancias."),
        ("Entrenamiento en nieve", "Sesiones cada mañana con feedback continuo: transiciones, economía de movimiento y gestión del esfuerzo en cada tipo de nieve y pendiente."),
        ("Vídeo y charlas", "Análisis de vídeo de tu técnica cada tarde, charlas de entrenamiento y nutrición, taller de material y mentalidad."),
        ("Fuerza y complementos", "Sesiones de gimnasio y rocódromo, y piscina cuando la instalación está abierta en esas fechas."),
        ("Médico y fisio", "Un médico en el equipo y un fisioterapeuta durante la semana para cuidarte mientras entrenas."),
        ("Informe personal", "Al terminar, un resumen con tus tests y un plan de mejora para seguir trabajando el resto de la temporada."),
        ("Un año de comunidad", "Acceso a Out Tracker Team durante un año para resolver dudas de entrenamiento, material o nutrición."),
    ],
    inc_note="No incluye: viaje hasta Tignes ni seguro. El seguro de accidentes con rescate en montaña es obligatorio y te recomendamos uno al inscribirte.",
    prog_h="Así es la semana",
    prog_p="Mañanas en la nieve, tardes de vídeo y trabajo complementario. Programa orientativo de la edición 2026: se ajusta a la nieve y al tiempo.",
    racing="Skimo Racing Week", touring="Ski Touring Week",
    racing_days=[("Llegada", "Check-in a las 16:00", "Charla de bienvenida a las 17:00 y cena"),
                 ("Día 1", "Técnica", "Vídeo y gimnasio"),
                 ("Día 2", "Deslizamiento", "Vídeo y rocódromo"),
                 ("Día 3", "Transiciones y vueltas maría", "SKIMO Sunset y vídeo"),
                 ("Día 4", "Test incremental", "Gimnasio"),
                 ("Día 5", "Resistencia", "Piscina y resultados del test"),
                 ("Día 6", "Circuito", "Tarde de despedida"),
                 ("Salida", "Desayuno y check-out", "Esquí opcional avisando")],
    touring_days=[("Llegada", "Check-in a las 16:00", "Charla de bienvenida a las 17:00 y cena"),
                  ("Día 1", "Técnica", "Vídeo y gimnasio"),
                  ("Día 2", "Deslizamiento", "Vídeo y rocódromo"),
                  ("Día 3", "Vueltas maría", "SKIMO Sunset y vídeo"),
                  ("Día 4", "Transiciones y técnica", "Vídeo y gimnasio"),
                  ("Día 5", "Excursión", "Tarde de despedida"),
                  ("Salida", "Desayuno y check-out", "Esquí opcional avisando")],
    day_h="Un día tipo",
    day=[("07:30", "Desayuno", "soft", 2), ("09:00 – 12:00", "Sesión de skimo en la nieve", "on", 5), ("13:00", "Comida", "soft", 2), ("16:00", "Análisis de vídeo", "", 2), ("17:00", "Gimnasio o rocódromo", "", 2), ("20:00", "Cena", "soft", 2)],
    team_h="El equipo",
    pablo_h="Pablo Ral",
    pablo_p="Fundador y director técnico del camp. Entrenador de resistencia especializado en esquí de montaña y divulgador con el mayor canal en español sobre skimo.",
    pablo=["Director técnico y entrenador de la selección chilena de skimo", "Entrena a deportistas de la Copa del Mundo ISMF", "Campeón de España de relevos (2021 y 2022) y subcampeón de España de sprint (2024)", "Ha competido en Pierra Menta, Trofeo Mezzalama y Tour du Rutor"],
    team=[("Daniel Izquierdo", "Entrenador · metodología"), ("Antonio Manuel Díaz", "Manager · médico"), ("José Carlos Núñez", "Nutrición"), ("Llorenç", "Fisioterapia"), ("Javi Martín", "Guía"), ("Víctor Pérez", "Foto y vídeo"), ("Joaquín", "Cocina")],
    team_note="Equipo de la edición 2026.",
    prac_h="Antes de venir",
    prac=[
        ("Cómo llegar", "El aeropuerto más cercano es Ginebra. En noviembre no hay lanzaderas compartidas ni buses directos, así que te indicamos al inscribirte la hora de recogida del transfer del grupo, antes de que compres el vuelo."),
        ("Seguro", "Obligatorio, para todo el viaje y con rescate en montaña: en Tignes los rescates no son gratuitos. Te recomendamos opciones válidas para residentes en España y en otros países."),
        ("Material", "Tras inscribirte recibes la lista completa y la guía del participante. Básicamente, tu material de invierno, ropa para gimnasio y piscina, y equipo de escalada si lo tienes."),
    ],
    faq_h="Preguntas frecuentes",
    faq=[
        ("¿Puedo venir si no entreno habitualmente?", "El camp exige buena forma cardiorrespiratoria y costumbre de entrenar 5-6 días a la semana. Si dudas, escríbenos y lo valoramos contigo."),
        ("¿Habrá nieve en noviembre?", "Tignes es de las pocas estaciones donde se esquía desde principios de noviembre, por su altitud, la cara norte y el glaciar de la Grande Motte. Si aun así no hubiera nieve, buscaremos contigo una nueva fecha o destino."),
        ("¿Es un camp guiado?", "No: es un camp de rendimiento. Cuando el terreno lo pide, contamos con guías de montaña o monitores titulados."),
        ("¿Las habitaciones son individuales?", "Son compartidas con otros participantes. Es parte de la experiencia de convivir una semana como un equipo."),
        ("¿Hay comida vegetariana, vegana o sin alérgenos?", "Sí. Lo indicas al reservar y el menú se adapta."),
        ("¿Cuántos participantes hay?", "Entre 6 y 8 por semana, para que el seguimiento sea de verdad individual."),
    ],
    cta_h="Plazas limitadas",
    price_label="Precio por participante",
    cta_p="La reserva se gestiona en la web de Pablo Ral. Si tienes dudas sobre qué semana te encaja, escríbenos antes.",
    contact="Escríbenos",
    foot="Tignes Training Camp · Tignes, Alpes franceses",
)

EN = dict(
    lang="en", other="/", other_label="ES", path="/en",
    title="Tignes Training Camp · Ski mountaineering camp in November",
    desc="A week of ski mountaineering training in Tignes in November, before the resort opens. A race week and a ski touring week, groups of 6 to 8.",
    nav=[("#weeks", "Weeks"), ("#included", "What's included"), ("#programme", "Programme"), ("#team", "Team"), ("#faq", "FAQ")],
    cta="Book your place",
    lake="Lac de Tignes · 2,100 m", motte="Grande Motte · 3,656 m",
    h1="Ski before <span>everyone</span>",
    lead="A week in Tignes in November, in the weeks before the resort opens: technique, incremental test, video and strength work, with a team that coaches World Cup athletes.",
    cta2="See both weeks",
    facts=[("2", "weeks in November"), ("6-8", "places per week"), ("6", "nights in a lakeside chalet"), ("2021", "first edition")],
    weeks_h="Two weeks, two goals",
    weeks_p="Pick the week that matches your level. Both share the house, the kitchen and the team; the pace and focus change.",
    weeks=[
        dict(dark=True, tag="Week 1 · Skimo Racing Week", date="6 – 13 Nov 2027",
             items=["For racers and those who want to start", "Used to training 5-6 days a week", "Race kit: boot, ski and binding under 2 kg", "Incremental test and performance report", "Group language: English"]),
        dict(dark=False, tag="Week 2 · Ski Touring Week", date="14 – 21 Nov 2027",
             items=["For ski tourers with previous experience", "Physical performance and efficiency on skis", "Uphill technique, kick turns, transitions and descent", "Closing tour around Tignes", "Group language: Spanish"]),
    ],
    week_btn="I want this week",
    inc_h="What's included",
    inc=[
        ("Accommodation", "Six nights in a chalet on the shore of Lake Tignes, in rooms shared with other participants."),
        ("All meals", "A cook in the house and menus set by a nutritionist. Vegetarian or vegan options, adapted to allergies and intolerances."),
        ("On-snow training", "Sessions every morning with constant feedback: transitions, movement economy and pacing on every kind of snow and slope."),
        ("Video and talks", "Video analysis of your technique every afternoon, talks on training and nutrition, a gear workshop and mindset sessions."),
        ("Strength and extras", "Gym and climbing wall sessions, and the pool when it is open on those dates."),
        ("Doctor and physio", "A doctor on the team and a physiotherapist during the week to look after you while you train."),
        ("Personal report", "At the end, a summary of your tests and an improvement plan for the rest of the season."),
        ("A year of community", "One year in Out Tracker Team to ask about training, gear or nutrition."),
    ],
    inc_note="Not included: travel to Tignes and insurance. Accident insurance with mountain rescue is mandatory; we recommend options when you sign up.",
    prog_h="How the week works",
    prog_p="Mornings on snow, afternoons for video and complementary work. Indicative programme from the 2026 edition: it adapts to snow and weather.",
    racing="Skimo Racing Week", touring="Ski Touring Week",
    racing_days=[("Arrival", "Check-in at 16:00", "Welcome talk at 17:00 and dinner"),
                 ("Day 1", "Technique", "Video and gym"),
                 ("Day 2", "Gliding", "Video and climbing wall"),
                 ("Day 3", "Transitions and kick turns", "SKIMO Sunset and video"),
                 ("Day 4", "Incremental test", "Gym"),
                 ("Day 5", "Endurance", "Pool and test results"),
                 ("Day 6", "Circuit", "Farewell evening"),
                 ("Departure", "Breakfast and check-out", "Optional skiing on request")],
    touring_days=[("Arrival", "Check-in at 16:00", "Welcome talk at 17:00 and dinner"),
                  ("Day 1", "Technique", "Video and gym"),
                  ("Day 2", "Gliding", "Video and climbing wall"),
                  ("Day 3", "Kick turns", "SKIMO Sunset and video"),
                  ("Day 4", "Transitions and technique", "Video and gym"),
                  ("Day 5", "Ski tour", "Farewell evening"),
                  ("Departure", "Breakfast and check-out", "Optional skiing on request")],
    day_h="A typical day",
    day=[("07:30", "Breakfast", "soft", 2), ("09:00 – 12:00", "Skimo session on snow", "on", 5), ("13:00", "Lunch", "soft", 2), ("16:00", "Video analysis", "", 2), ("17:00", "Gym or climbing wall", "", 2), ("20:00", "Dinner", "soft", 2)],
    team_h="The team",
    pablo_h="Pablo Ral",
    pablo_p="Founder and technical director of the camp. Endurance coach specialised in ski mountaineering, with the largest Spanish-language channel on skimo.",
    pablo=["Technical director and coach of the Chilean skimo team", "Coaches athletes on the ISMF World Cup", "Spanish relay champion (2021 and 2022) and Spanish sprint runner-up (2024)", "Has raced Pierra Menta, Trofeo Mezzalama and Tour du Rutor"],
    team=[("Daniel Izquierdo", "Coach · methodology"), ("Antonio Manuel Díaz", "Manager · doctor"), ("José Carlos Núñez", "Nutrition"), ("Llorenç", "Physiotherapy"), ("Javi Martín", "Guide"), ("Víctor Pérez", "Photo and video"), ("Joaquín", "Cook")],
    team_note="2026 edition team.",
    prac_h="Before you come",
    prac=[
        ("Getting there", "The nearest airport is Geneva. In November there are no shared shuttles or direct buses, so when you sign up we give you the group transfer pick-up time, before you book your flight."),
        ("Insurance", "Mandatory, for the whole trip and with mountain rescue: rescues in Tignes are not free. We recommend options for residents of Spain and of other countries."),
        ("Gear", "After signing up you get the full list and the participant guide. Basically your winter kit, clothes for gym and pool, and climbing gear if you have it."),
    ],
    faq_h="FAQ",
    faq=[
        ("Can I come if I don't train regularly?", "The camp needs good aerobic fitness and the habit of training 5-6 days a week. If in doubt, write to us and we'll assess it with you."),
        ("Will there be snow in November?", "Tignes is one of the few resorts where you can ski from early November, thanks to its altitude, north faces and the Grande Motte glacier. If there were no snow, we would find a new date or place with you."),
        ("Is it a guided camp?", "No: it is a performance camp. When the terrain requires it, we work with mountain guides or certified instructors."),
        ("Are rooms single?", "They are shared with other participants. Living together as a team for a week is part of the experience."),
        ("Is there vegetarian, vegan or allergen-free food?", "Yes. Tell us when you book and the menu adapts."),
        ("How many participants?", "Between 6 and 8 per week, so coaching is truly individual."),
    ],
    cta_h="Limited places",
    price_label="Price per participant",
    cta_p="Booking is handled on Pablo Ral's website. If you are unsure which week suits you, write to us first.",
    contact="Contact us",
    foot="Tignes Training Camp · Tignes, French Alps",
)

IDS_ES = ["semanas", "incluye", "programa", "equipo", "faq"]
IDS_EN = ["weeks", "included", "programme", "team", "faq"]


def hero_svg(t):
    return f'''<svg viewBox="0 0 1440 620" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{t["motte"]}, {t["lake"]}">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10212B"/><stop offset=".55" stop-color="#3a3240"/><stop offset=".85" stop-color="#EB5B30"/><stop offset="1" stop-color="#FF8a52"/></linearGradient>
<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a44"/><stop offset="1" stop-color="#10212B"/></linearGradient>
</defs>
<rect width="1440" height="620" fill="url(#sky)"/>
<circle cx="1050" cy="300" r="70" fill="#FF4A17" opacity=".9"/>
<g fill="#F4F1EB" opacity=".75"><circle cx="160" cy="70" r="1.6"/><circle cx="320" cy="40" r="1.2"/><circle cx="520" cy="95" r="1.4"/><circle cx="760" cy="50" r="1.1"/><circle cx="1220" cy="80" r="1.5"/><circle cx="1360" cy="40" r="1.2"/><circle cx="980" cy="120" r="1"/></g>
<path d="M0 360 L180 250 L300 320 L430 210 L560 300 L700 150 L800 230 L860 190 L980 300 L1120 220 L1260 300 L1440 240 L1440 620 L0 620Z" fill="#1b2c36"/>
<path d="M480 380 L640 240 L700 150 L760 205 L830 170 L940 270 L1040 330 L1120 380Z" fill="#F4F1EB"/>
<path d="M700 150 L760 205 L720 260 L700 330 L660 280 L640 240Z" fill="#d9d4ca"/>
<path d="M830 170 L940 270 L880 300 L860 240Z" fill="#d9d4ca"/>
<path d="M0 430 L120 360 L260 400 L400 330 L520 390 L640 350 L780 410 L900 360 L1040 400 L1180 350 L1320 390 L1440 360 L1440 620 L0 620Z" fill="#F4F1EB"/>
<path d="M0 440 L140 420 L300 450 L470 410 L640 440 L820 420 L1000 450 L1180 415 L1440 440 L1440 620 L0 620Z" fill="#e9e4da"/>
<path d="M600 300 C 640 330, 610 350, 660 370 S 700 410, 760 420" fill="none" stroke="#EB5B30" stroke-width="3" stroke-dasharray="6 7" stroke-linecap="round"/>
<g fill="#111"><path d="M655 361 l4 -14 l5 0 l2 14z"/><circle cx="661" cy="343" r="4"/><path d="M646 366 l28 3" stroke="#111" stroke-width="2"/></g>
<g fill="#111"><path d="M705 397 l4 -14 l5 0 l2 14z"/><circle cx="711" cy="379" r="4"/><path d="M696 402 l28 3" stroke="#111" stroke-width="2"/></g>
<ellipse cx="420" cy="520" rx="420" ry="52" fill="url(#lake)"/>
<g fill="#10212B"><rect x="900" y="470" width="70" height="40"/><path d="M890 472 L935 440 L980 472Z"/><rect x="990" y="480" width="54" height="30"/><path d="M982 482 L1017 458 L1052 482Z"/><rect x="1070" y="476" width="62" height="34"/><path d="M1062 478 L1101 450 L1140 478Z"/></g>
<g fill="#FF4A17"><rect x="912" y="482" width="8" height="8"/><rect x="940" y="482" width="8" height="8"/><rect x="1004" y="490" width="7" height="7"/><rect x="1088" y="488" width="8" height="8"/></g>
<g font-family="Google Sans, system-ui, sans-serif" font-size="20" font-weight="700" fill="#F4F1EB">
<path d="M700 150 L700 92" stroke="#F4F1EB" stroke-width="1.5"/><text x="712" y="100">{t["motte"]}</text>
<path d="M420 505 L420 470" stroke="#F4F1EB" stroke-width="1.5"/><text x="432" y="466" fill="#10212B">{t["lake"]}</text>
</g>
</svg>'''


def e(s):
    return html.escape(s, quote=True)


def page(t, ids):
    nav = "".join(f'<a href="#{i}">{e(lbl)}</a>' for i, (_, lbl) in zip(ids, t["nav"]))
    facts = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in t["facts"])
    weeks = "".join(
        f'<article class="week{" dark" if w["dark"] else ""}"><span class="tag">{e(w["tag"])}</span>'
        f'<div class="date">{e(w["date"])}</div><ul>{"".join(f"<li>{e(i)}</li>" for i in w["items"])}</ul>'
        f'<a class="btn" href="{SIGNUP}">{e(t["week_btn"])}</a></article>' for w in t["weeks"])
    inc = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in t["inc"])
    days = lambda ds: "".join(f"<li><b>{e(d)}</b><span>{e(m)}<em>{e(a)}</em></span></li>" for d, m, a in ds)
    col = 1
    bar = ""
    for time, what, cls, span in t["day"]:
        bar += f'<div class="{cls}" style="grid-column:{col} / span {span}"><small>{e(time)}</small>{e(what)}</div>'
        col += span
    pablo = "".join(f"<li>{e(i)}</li>" for i in t["pablo"])
    team = "".join(f"<div><b>{e(n)}</b><span>{e(r)}</span></div>" for n, r in t["team"])
    prac = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in t["prac"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    other_lang = "es" if t["lang"] == "en" else "en"
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{SITE}{t["path"]}">
<link rel="alternate" hreflang="{t["lang"]}" href="{SITE}{t["path"]}">
<link rel="alternate" hreflang="{other_lang}" href="{SITE}{t["other"]}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{SITE}{t["path"]}">
<meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Google+Sans:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header><div class="wrap"><a class="logo" href="{t["path"]}">TTC<b>.</b></a><nav>{nav}</nav>
<a class="lang" href="{t["other"]}" hreflang="{other_lang}">{t["other_label"]}</a><a class="btn" href="{SIGNUP}">{e(t["cta"])}</a></div></header>
<main>
<section class="hero">{hero_svg(t)}
<div class="wrap copy"><h1>{t["h1"]}</h1><p class="lead">{e(t["lead"])}</p>
<div class="ctas"><a class="btn" href="{SIGNUP}">{e(t["cta"])}</a><a class="btn ghost" href="#{ids[0]}">{e(t["cta2"])}</a></div>
<div class="facts">{facts}</div></div></section>

<section id="{ids[0]}"><div class="wrap"><h2>{e(t["weeks_h"])}</h2><p class="lead muted">{e(t["weeks_p"])}</p>
<div class="weeks">{weeks}</div></div></section>

<section id="{ids[1]}" class="inc"><div class="wrap"><h2>{e(t["inc_h"])}</h2><div class="grid">{inc}</div>
<p class="note">{e(t["inc_note"])}</p></div></section>

<section id="{ids[2]}"><div class="wrap"><h2>{e(t["prog_h"])}</h2><p class="lead muted">{e(t["prog_p"])}</p>
<div class="prog"><div><h3>{e(t["racing"])}</h3><ul class="days">{days(t["racing_days"])}</ul></div>
<div><h3>{e(t["touring"])}</h3><ul class="days">{days(t["touring_days"])}</ul></div></div>
<div class="day"><h3>{e(t["day_h"])}</h3><div class="bar">{bar}</div></div></div></section>

<section id="{ids[3]}" class="team"><div class="wrap"><h2>{e(t["team_h"])}</h2>
<div class="pablo"><div><h3>{e(t["pablo_h"])}</h3><p>{e(t["pablo_p"])}</p></div><ul>{pablo}</ul></div>
<div class="people">{team}</div><p class="muted" style="margin-top:16px;color:#b9b3a8">{e(t["team_note"])}</p></div></section>

<section><div class="wrap"><h2>{e(t["prac_h"])}</h2><div class="cols">{prac}</div></div></section>

<section id="{ids[4]}" style="padding-top:0"><div class="wrap"><h2>{e(t["faq_h"])}</h2>{faq}</div></section>

<section class="cta"><div class="wrap"><h2>{e(t["cta_h"])}</h2><p class="muted" style="color:#cfc9bd;margin:0">{e(t["price_label"])}</p>
<div class="price">2.500 €</div><p class="lead">{e(t["cta_p"])}</p>
<div class="ctas" style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center"><a class="btn" href="{SIGNUP}">{e(t["cta"])}</a><a class="btn ghost" href="{CONTACT}">{e(t["contact"])}</a></div></div></section>
</main>
<footer><div class="wrap"><span>{e(t["foot"])}</span>
<span><a href="https://www.instagram.com/pabloral98/">Instagram</a> · <a href="https://www.youtube.com/@PabloRAL">YouTube</a> · <a href="{CONTACT}">{e(t["contact"])}</a></span></div></footer>
</body>
</html>
'''


(ROOT / "index.html").write_text(page(ES, IDS_ES), encoding="utf-8")
(ROOT / "en.html").write_text(page(EN, IDS_EN).replace("2.500 €", "€2,500"), encoding="utf-8")
(ROOT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#212121"/><text x="32" y="44" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-size="26" font-weight="900" fill="#fff">TT<tspan fill="#EB5B30">C</tspan></text></svg>\n', encoding="utf-8")
print("ok")
