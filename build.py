"""Genera index.html (ES) y en.html (EN) desde un único texto.
Uso: python3 build.py · Edita los textos de ES / EN y vuelve a ejecutar.
PROVISIONAL = True mientras la web vive en globalskimo.github.io (no indexar)."""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
PROVISIONAL = True
SITE = "https://tignestrainingcamp.com"
SIGNUP = "https://pabloral.com/reserva-ttc/"
CONTACT = "https://pabloral.com/contacto/"
YT = "s0Srthd1eRI"  # «El Mejor Training Camp de Skimo para Competir», TTC 2025

ES = dict(
    lang="es", file="index.html", other="en.html", other_label="EN", path="/",
    title="Tignes Training Camp · Camp de esquí de montaña en noviembre",
    desc="Una semana entrenando esquí de montaña en Tignes en noviembre, antes de que abra la estación. Semana de competición y semana de ski touring, grupos de 6 a 8 personas.",
    nav=["Semanas", "Incluye", "Programa", "Opiniones", "Equipo", "Preguntas"],
    ids=["semanas", "incluye", "programa", "opiniones", "equipo", "faq"],
    cta="Reserva tu plaza",
    kicker="Tignes · Alpes franceses · noviembre 2027",
    h1="Esquía antes que nadie",
    lead="Una semana en Tignes antes de que abra la estación: técnica, test incremental, vídeo y fuerza, con un equipo que entrena a deportistas de Copa del Mundo.",
    cta2="Ver las semanas",
    facts=[("2", "semanas en noviembre"), ("6-8", "plazas por semana"), ("6", "noches en chalet junto al lago"), ("2021", "primera edición")],
    intro_h="Una semana que adelanta años",
    intro=["En noviembre Tignes está tranquilo, el glaciar ya tiene nieve y el resto de los Alpes todavía espera. Es el momento de entrenar con calma y con método.",
           "Vives una semana como un deportista profesional: mañanas en la nieve, tardes de vídeo y gimnasio, cocina pensada por un nutricionista y un equipo pendiente de cada detalle."],
    weeks_h="Elige tu semana",
    weeks=[
        dict(img="tecnica", tag="Semana 1", name="Skimo Racing Week", date="6 – 13 nov 2027",
             items=["Para quien compite o quiere empezar a hacerlo", "Hábito de entrenar 5-6 días a la semana", "Material de competición: bota, esquí y fijación por debajo de 2 kg", "Test incremental e informe de rendimiento", "Grupo en inglés"]),
        dict(img="travesia", tag="Semana 2", name="Ski Touring Week", date="14 – 21 nov 2027",
             items=["Para esquiadores de montaña con experiencia previa", "Rendimiento físico y eficiencia con los esquís", "Técnica de subida, vueltas maría, transiciones y bajada", "Excursión de cierre por el entorno de Tignes", "Grupo en español"]),
    ],
    week_btn="Quiero esta semana",
    inc_h="Qué incluye",
    inc=[
        ("Alojamiento", "Seis noches en un chalet a orillas del lago de Tignes, en habitaciones compartidas."),
        ("Todas las comidas", "Cocinero en casa y menús ajustados por un nutricionista, adaptados a dietas, alergias e intolerancias."),
        ("Entrenamiento en nieve", "Cada mañana, con feedback continuo: transiciones, economía de movimiento y gestión del esfuerzo."),
        ("Vídeo y charlas", "Análisis de vídeo cada tarde, charlas de entrenamiento y nutrición, taller de material y mentalidad."),
        ("Fuerza y complementos", "Gimnasio y rocódromo, y piscina cuando la instalación abre en esas fechas."),
        ("Médico y fisio", "Un médico en el equipo y un fisioterapeuta durante la semana."),
        ("Informe personal", "Tus tests y un plan de mejora para el resto de la temporada."),
        ("Un año de comunidad", "Acceso a Out Tracker Team para dudas de entrenamiento, material o nutrición."),
    ],
    inc_note="No incluye el viaje hasta Tignes ni el seguro. El seguro de accidentes con rescate en montaña es obligatorio.",
    prog_h="Así es la semana",
    prog_p="Programa orientativo de la edición 2026. Se adapta a la nieve y al tiempo.",
    racing="Skimo Racing Week", touring="Ski Touring Week",
    racing_days=[("Llegada", "Check-in a las 16:00", "Bienvenida a las 17:00 y cena"),
                 ("Día 1", "Técnica", "Vídeo y gimnasio"),
                 ("Día 2", "Deslizamiento", "Vídeo y rocódromo"),
                 ("Día 3", "Transiciones y vueltas maría", "SKIMO Sunset y vídeo"),
                 ("Día 4", "Test incremental", "Gimnasio"),
                 ("Día 5", "Resistencia", "Piscina y resultados del test"),
                 ("Día 6", "Circuito", "Tarde de despedida"),
                 ("Salida", "Desayuno y check-out", "Esquí opcional avisando")],
    touring_days=[("Llegada", "Check-in a las 16:00", "Bienvenida a las 17:00 y cena"),
                  ("Día 1", "Técnica", "Vídeo y gimnasio"),
                  ("Día 2", "Deslizamiento", "Vídeo y rocódromo"),
                  ("Día 3", "Vueltas maría", "SKIMO Sunset y vídeo"),
                  ("Día 4", "Transiciones y técnica", "Vídeo y gimnasio"),
                  ("Día 5", "Excursión", "Tarde de despedida"),
                  ("Salida", "Desayuno y check-out", "Esquí opcional avisando")],
    day_h="Un día tipo",
    day=[("07:30", "Desayuno"), ("09:00", "Sesión en la nieve hasta las 12:00"), ("13:00", "Comida"), ("16:00", "Análisis de vídeo"), ("17:00", "Gimnasio o rocódromo"), ("20:00", "Cena")],
    gallery_h="Noviembre en Tignes",
    gallery_alt=["Grupo en una cresta nevada bajo nubes", "Fila de esquiadores subiendo por una huella", "Cumbres rocosas nevadas con cielo azul", "Esquiadora en una vuelta maría con los esquís a la espalda", "Test incremental con portátil en el gimnasio", "Mesa con platos preparados por el cocinero", "Salón del chalet con vistas a la montaña", "Panorama de los Alpes nevados"],
    rev_h="Lo que cuentan",
    rev_p="Participantes de la edición 2025, en el vídeo resumen de Pablo.",
    quotes=[("Ha sido como vivir en una semana cinco, seis o siete años de evolución deportiva en el esquí de montaña.", "Participante · TTC 2025"),
            ("Te sientes realmente como si fueses un atleta de alto rendimiento: controlado desde la nutrición, los entrenamientos y la técnica.", "Participante · TTC 2025"),
            ("No ha sido solo esquí, ha sido un 360: nutrición, control mental… y terminas con un poco de melancolía.", "Participante · TTC 2025")],
    play="Ver el vídeo de la edición 2025",
    yt_note="Al reproducirlo se carga YouTube.",
    team_h="El equipo",
    pablo_h="Pablo Ral",
    pablo_role="Fundador y director técnico",
    pablo=["Director técnico y entrenador de la selección chilena de skimo", "Entrena a deportistas de la Copa del Mundo ISMF", "Campeón de España de relevos (2021 y 2022) y subcampeón de España de sprint (2024)", "Ha competido en Pierra Menta, Trofeo Mezzalama y Tour du Rutor"],
    team=[("Daniel Izquierdo", "Entrenador · metodología"), ("Antonio Manuel Díaz", "Manager · médico"), ("José Carlos Núñez", "Nutrición"), ("Llorenç", "Fisioterapia"), ("Javi Martín", "Guía"), ("Víctor Pérez", "Foto y vídeo"), ("Joaquín", "Cocina")],
    team_note="Equipo de la edición 2026. Fotos de Víctor Pérez.",
    prac_h="Antes de venir",
    prac=[("Cómo llegar", "El aeropuerto más cercano es Ginebra. En noviembre no hay lanzaderas ni buses directos: al inscribirte te damos la hora del transfer del grupo, antes de que compres el vuelo."),
          ("Seguro", "Obligatorio, para todo el viaje y con rescate en montaña: en Tignes los rescates no son gratuitos. Te recomendamos opciones para residentes en España y en otros países."),
          ("Material", "Tras inscribirte recibes la lista completa y la guía del participante: tu material de invierno, ropa de gimnasio y piscina, y equipo de escalada si lo tienes.")],
    faq_h="Preguntas frecuentes",
    faq=[("¿Puedo venir si no entreno habitualmente?", "El camp exige buena forma cardiorrespiratoria y costumbre de entrenar 5-6 días a la semana. Si dudas, escríbenos y lo valoramos contigo."),
         ("¿Habrá nieve en noviembre?", "Tignes es de las pocas estaciones donde se esquía desde principios de noviembre, por su altitud, la cara norte y el glaciar de la Grande Motte. Si aun así no hubiera nieve, buscaremos contigo otra fecha o destino."),
         ("¿Es un camp guiado?", "No: es un camp de rendimiento. Cuando el terreno lo pide, contamos con guías de montaña o monitores titulados."),
         ("¿Las habitaciones son individuales?", "Son compartidas con otros participantes. Convivir una semana como un equipo es parte de la experiencia."),
         ("¿Hay comida vegetariana, vegana o sin alérgenos?", "Sí. Lo indicas al reservar y el menú se adapta."),
         ("¿Cuántos participantes hay?", "Entre 6 y 8 por semana, para que el seguimiento sea de verdad individual.")],
    cta_h="Plazas limitadas",
    price_label="Precio por participante",
    price="2.500 €",
    cta_p="La reserva se gestiona en la web de Pablo Ral. Si dudas qué semana te encaja, escríbenos antes.",
    contact="Escríbenos",
    foot="Tignes Training Camp · Tignes, Alpes franceses",
)

EN = dict(
    lang="en", file="en.html", other="index.html", other_label="ES", path="/en",
    title="Tignes Training Camp · Ski mountaineering camp in November",
    desc="A week of ski mountaineering training in Tignes in November, before the resort opens. A race week and a ski touring week, groups of 6 to 8.",
    nav=["Weeks", "Included", "Programme", "Reviews", "Team", "FAQ"],
    ids=["weeks", "included", "programme", "reviews", "team", "faq"],
    cta="Book your place",
    kicker="Tignes · French Alps · November 2027",
    h1="Ski before everyone",
    lead="A week in Tignes before the resort opens: technique, incremental test, video and strength work, with a team that coaches World Cup athletes.",
    cta2="See the weeks",
    facts=[("2", "weeks in November"), ("6-8", "places per week"), ("6", "nights in a lakeside chalet"), ("2021", "first edition")],
    intro_h="One week that moves you years ahead",
    intro=["In November Tignes is quiet, the glacier already has snow and the rest of the Alps are still waiting. It is the time to train calmly and with method.",
           "You live a week like a professional athlete: mornings on snow, afternoons of video and gym, food planned by a nutritionist and a team looking after every detail."],
    weeks_h="Choose your week",
    weeks=[
        dict(img="tecnica", tag="Week 1", name="Skimo Racing Week", date="6 – 13 Nov 2027",
             items=["For racers and those who want to start", "Used to training 5-6 days a week", "Race kit: boot, ski and binding under 2 kg", "Incremental test and performance report", "Group in English"]),
        dict(img="travesia", tag="Week 2", name="Ski Touring Week", date="14 – 21 Nov 2027",
             items=["For ski tourers with previous experience", "Physical performance and efficiency on skis", "Uphill technique, kick turns, transitions and descent", "Closing tour around Tignes", "Group in Spanish"]),
    ],
    week_btn="I want this week",
    inc_h="What's included",
    inc=[
        ("Accommodation", "Six nights in a chalet on the shore of Lake Tignes, in shared rooms."),
        ("All meals", "A cook in the house and menus set by a nutritionist, adapted to diets, allergies and intolerances."),
        ("On-snow training", "Every morning, with constant feedback: transitions, movement economy and pacing."),
        ("Video and talks", "Video analysis every afternoon, talks on training and nutrition, a gear workshop and mindset."),
        ("Strength and extras", "Gym and climbing wall, and the pool when it is open on those dates."),
        ("Doctor and physio", "A doctor on the team and a physiotherapist during the week."),
        ("Personal report", "Your tests and an improvement plan for the rest of the season."),
        ("A year of community", "Access to Out Tracker Team for questions on training, gear or nutrition."),
    ],
    inc_note="Travel to Tignes and insurance are not included. Accident insurance with mountain rescue is mandatory.",
    prog_h="How the week works",
    prog_p="Indicative programme from the 2026 edition. It adapts to snow and weather.",
    racing="Skimo Racing Week", touring="Ski Touring Week",
    racing_days=[("Arrival", "Check-in at 16:00", "Welcome at 17:00 and dinner"),
                 ("Day 1", "Technique", "Video and gym"),
                 ("Day 2", "Gliding", "Video and climbing wall"),
                 ("Day 3", "Transitions and kick turns", "SKIMO Sunset and video"),
                 ("Day 4", "Incremental test", "Gym"),
                 ("Day 5", "Endurance", "Pool and test results"),
                 ("Day 6", "Circuit", "Farewell evening"),
                 ("Departure", "Breakfast and check-out", "Optional skiing on request")],
    touring_days=[("Arrival", "Check-in at 16:00", "Welcome at 17:00 and dinner"),
                  ("Day 1", "Technique", "Video and gym"),
                  ("Day 2", "Gliding", "Video and climbing wall"),
                  ("Day 3", "Kick turns", "SKIMO Sunset and video"),
                  ("Day 4", "Transitions and technique", "Video and gym"),
                  ("Day 5", "Ski tour", "Farewell evening"),
                  ("Departure", "Breakfast and check-out", "Optional skiing on request")],
    day_h="A typical day",
    day=[("07:30", "Breakfast"), ("09:00", "Session on snow until 12:00"), ("13:00", "Lunch"), ("16:00", "Video analysis"), ("17:00", "Gym or climbing wall"), ("20:00", "Dinner")],
    gallery_h="November in Tignes",
    gallery_alt=["Group on a snowy ridge under clouds", "Line of skiers climbing a skin track", "Snowy rocky peaks under a blue sky", "Skier on a kick turn with skis on the back", "Incremental test with a laptop in the gym", "Table with dishes prepared by the cook", "Chalet living room with mountain views", "Panorama of the snowy Alps"],
    rev_h="What they say",
    rev_p="Participants of the 2025 edition, from Pablo's recap video.",
    quotes=[("It was like living five, six or seven years of progress in ski mountaineering in one week.", "Participant · TTC 2025"),
            ("You really feel like a high-performance athlete: nutrition, training and technique all taken care of.", "Participant · TTC 2025"),
            ("It wasn't just skiing, it was a full 360: nutrition, mental strength… and you leave a little nostalgic.", "Participant · TTC 2025")],
    play="Watch the 2025 edition video",
    yt_note="Playing it loads YouTube. Video in Spanish.",
    team_h="The team",
    pablo_h="Pablo Ral",
    pablo_role="Founder and technical director",
    pablo=["Technical director and coach of the Chilean skimo team", "Coaches athletes on the ISMF World Cup", "Spanish relay champion (2021 and 2022) and Spanish sprint runner-up (2024)", "Has raced Pierra Menta, Trofeo Mezzalama and Tour du Rutor"],
    team=[("Daniel Izquierdo", "Coach · methodology"), ("Antonio Manuel Díaz", "Manager · doctor"), ("José Carlos Núñez", "Nutrition"), ("Llorenç", "Physiotherapy"), ("Javi Martín", "Guide"), ("Víctor Pérez", "Photo and video"), ("Joaquín", "Cook")],
    team_note="2026 edition team. Photos by Víctor Pérez.",
    prac_h="Before you come",
    prac=[("Getting there", "The nearest airport is Geneva. In November there are no shuttles or direct buses: when you sign up we give you the group transfer time, before you book your flight."),
          ("Insurance", "Mandatory, for the whole trip and with mountain rescue: rescues in Tignes are not free. We recommend options for residents of Spain and of other countries."),
          ("Gear", "After signing up you get the full list and the participant guide: your winter kit, gym and pool clothes, and climbing gear if you have it.")],
    faq_h="FAQ",
    faq=[("Can I come if I don't train regularly?", "The camp needs good aerobic fitness and the habit of training 5-6 days a week. If in doubt, write to us and we'll assess it with you."),
         ("Will there be snow in November?", "Tignes is one of the few resorts where you can ski from early November, thanks to its altitude, north faces and the Grande Motte glacier. If there were no snow, we would find another date or place with you."),
         ("Is it a guided camp?", "No: it is a performance camp. When the terrain requires it, we work with mountain guides or certified instructors."),
         ("Are rooms single?", "They are shared with other participants. Living together as a team for a week is part of the experience."),
         ("Is there vegetarian, vegan or allergen-free food?", "Yes. Tell us when you book and the menu adapts."),
         ("How many participants?", "Between 6 and 8 per week, so coaching is truly individual.")],
    cta_h="Limited places",
    price_label="Price per participant",
    price="€2,500",
    cta_p="Booking is handled on Pablo Ral's website. If you are unsure which week suits you, write to us first.",
    contact="Contact us",
    foot="Tignes Training Camp · Tignes, French Alps",
)

GALLERY = ["hero", "subida", "cumbres", "vuelta", "test", "comida", "salon", "panorama"]


def e(s):
    return html.escape(s, quote=True)


def page(t):
    ids = t["ids"]
    nav = "".join(f'<a href="#{i}">{e(l)}</a>' for i, l in zip(ids, t["nav"]))
    facts = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in t["facts"])
    weeks = "".join(
        f'<article class="week"><img src="img/{w["img"]}.jpg" alt="" loading="lazy" width="1600" height="1067">'
        f'<div class="wk"><span class="tag">{e(w["tag"])} · {e(w["date"])}</span><h3>{e(w["name"])}</h3>'
        f'<ul>{"".join(f"<li>{e(i)}</li>" for i in w["items"])}</ul>'
        f'<a class="btn" href="{SIGNUP}">{e(t["week_btn"])}</a></div></article>' for w in t["weeks"])
    inc = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in t["inc"])
    days = lambda ds: "".join(f"<li><b>{e(d)}</b><span>{e(m)}<em>{e(a)}</em></span></li>" for d, m, a in ds)
    day = "".join(f"<li><b>{e(h)}</b><span>{e(w)}</span></li>" for h, w in t["day"])
    gal = "".join(f'<figure><img src="img/{g}.jpg" alt="{e(a)}" loading="lazy"></figure>' for g, a in zip(GALLERY, t["gallery_alt"]))
    quotes = "".join(f"<blockquote><p>«{e(q)}»</p><cite>{e(c)}</cite></blockquote>" if t["lang"] == "es" else f"<blockquote><p>“{e(q)}”</p><cite>{e(c)}</cite></blockquote>" for q, c in t["quotes"])
    pablo = "".join(f"<li>{e(i)}</li>" for i in t["pablo"])
    team = "".join(f"<div><b>{e(n)}</b><span>{e(r)}</span></div>" for n, r in t["team"])
    prac = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in t["prac"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    other_lang = "en" if t["lang"] == "es" else "es"
    robots = '<meta name="robots" content="noindex">\n' if PROVISIONAL else ""
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
{robots}<link rel="canonical" href="{SITE}{t["path"]}">
<link rel="alternate" hreflang="{other_lang}" href="{SITE}{'/en' if other_lang == 'en' else '/'}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{SITE}/img/hero.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Google+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header id="top"><div class="wrap"><a class="logo" href="{t["file"]}">TTC<b>.</b></a><nav>{nav}</nav>
<a class="lang" href="{t["other"]}" hreflang="{other_lang}">{t["other_label"]}</a><a class="btn sm" href="{SIGNUP}">{e(t["cta"])}</a></div></header>
<main>
<section class="hero">
<video autoplay muted loop playsinline preload="metadata" poster="img/lago-poster.jpg" aria-hidden="true"><source src="video/lago.mp4" type="video/mp4"></video>
<div class="shade"></div>
<div class="wrap copy"><p class="kicker">{e(t["kicker"])}</p><h1>{e(t["h1"])}</h1><p class="lead">{e(t["lead"])}</p>
<div class="ctas"><a class="btn" href="{SIGNUP}">{e(t["cta"])}</a><a class="btn ghost" href="#{ids[0]}">{e(t["cta2"])}</a></div></div>
</section>
<div class="facts"><div class="wrap">{facts}</div></div>

<section class="intro"><div class="wrap split"><h2>{e(t["intro_h"])}</h2><div>{"".join(f"<p>{e(p)}</p>" for p in t["intro"])}</div></div></section>

<section id="{ids[0]}" class="tight"><div class="wrap"><h2>{e(t["weeks_h"])}</h2><div class="weeks">{weeks}</div></div></section>

<section id="{ids[1]}" class="dark"><div class="wrap inc"><figure class="tall"><img src="img/transiciones.jpg" alt="" loading="lazy"></figure>
<div><h2>{e(t["inc_h"])}</h2><div class="grid">{inc}</div><p class="note">{e(t["inc_note"])}</p></div></div></section>

<section id="{ids[2]}"><div class="wrap"><div class="split"><h2>{e(t["prog_h"])}</h2><p class="muted">{e(t["prog_p"])}</p></div>
<div class="prog"><div><h3>{e(t["racing"])}</h3><ul class="days">{days(t["racing_days"])}</ul></div>
<div><h3>{e(t["touring"])}</h3><ul class="days">{days(t["touring_days"])}</ul></div>
<div class="daybox"><h3>{e(t["day_h"])}</h3><ol class="day">{day}</ol><img src="img/gimnasio.jpg" alt="" loading="lazy"></div></div></div></section>

<section class="gallery-sec"><div class="wrap gh"><h2>{e(t["gallery_h"])}</h2><div class="arrows"><button type="button" data-d="-1" aria-label="←">←</button><button type="button" data-d="1" aria-label="→">→</button></div></div>
<div class="gallery" tabindex="0">{gal}</div></section>

<section id="{ids[3]}" class="dark"><div class="wrap"><div class="split"><h2>{e(t["rev_h"])}</h2><p class="muted">{e(t["rev_p"])}</p></div>
<div class="quotes">{quotes}</div>
<button class="yt" type="button" data-id="{YT}"><img src="img/grupo.jpg" alt="" loading="lazy"><span class="play">▶</span><span class="yl">{e(t["play"])}</span></button>
<p class="muted small">{e(t["yt_note"])}</p></div></section>

<section id="{ids[4]}"><div class="wrap"><h2>{e(t["team_h"])}</h2>
<div class="pablo"><div><h3>{e(t["pablo_h"])}</h3><p class="role">{e(t["pablo_role"])}</p></div><ul>{pablo}</ul></div>
<div class="people">{team}</div><p class="muted small">{e(t["team_note"])}</p></div></section>

<section class="tight sand"><div class="wrap"><h2>{e(t["prac_h"])}</h2><div class="cols">{prac}</div></div></section>

<section id="{ids[5]}"><div class="wrap split"><h2>{e(t["faq_h"])}</h2><div>{faq}</div></div></section>

<section class="cta"><img src="img/panorama.jpg" alt="" loading="lazy"><div class="shade"></div><div class="wrap">
<h2>{e(t["cta_h"])}</h2><p class="pl">{e(t["price_label"])}</p><div class="price">{e(t["price"])}</div><p class="lead">{e(t["cta_p"])}</p>
<div class="ctas"><a class="btn" href="{SIGNUP}">{e(t["cta"])}</a><a class="btn ghost" href="{CONTACT}">{e(t["contact"])}</a></div></div></section>
</main>
<footer><div class="wrap"><span>{e(t["foot"])}</span>
<span><a href="https://www.instagram.com/pabloral98/">Instagram</a> · <a href="https://www.youtube.com/@PabloRAL">YouTube</a> · <a href="{CONTACT}">{e(t["contact"])}</a></span></div></footer>
<script src="site.js"></script>
</body>
</html>
'''


(ROOT / "index.html").write_text(page(ES), encoding="utf-8")
(ROOT / "en.html").write_text(page(EN), encoding="utf-8")
print("ok")
