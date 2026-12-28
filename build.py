"""Genera index.html (ES) y en.html (EN) desde un único texto.
Uso: python3 build.py · Edita los textos de ES / EN y vuelve a ejecutar.
PROVISIONAL = True mientras la web vive en globalskimo.github.io (no indexar).
Sin sección de equipo: decisión de Antonio (28-12-2026)."""
import html, pathlib

ROOT = pathlib.Path(__file__).parent
PROVISIONAL = True
SITE = "https://tignestrainingcamp.com"

# Vídeo de portada: video/hero.mp4 (1080p) y hero-m.mp4 (móvil), montados con video/montage.swift y video/plan.txt (sin dron).
# Google Form «TTC 2027 · Priority List» (cuenta Global Skimo)
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSfYX8sg9HY12Ya2qV99hodVK3XbwnPYoez1nXg3QAAm0r2deA"
F = dict(name="entry.741930871", email="entry.1668159013", phone="entry.1504773850",
         place="entry.861048831", week="entry.858654246", exp="entry.787541401",
         lang="entry.495292382", consent="entry.1990457567")
# Valores exactos de las opciones del formulario (se envían siempre en español)
WEEK_VALUES = ["Semana 1 · Competición", "Semana 2 · Ski Touring", "Aún no lo sé"]
CONSENT_VALUE = "Acepto que el Tignes Training Camp guarde mis datos para contactarme sobre el camp"

WEEK_VIDEOS = ["QjGlsW4Xzpo", "GGCPNmF0LKM"]
# Testimonios en vídeo (id, nombre). Sin Antonio Díaz ni Antonio (decisión de Antonio).
VID_RACE = [("LI6ekYnvx7E", "Montse"), ("VfVad2JCeog", "Daniel"), ("ltnhhO0GIAQ", "Gerard"),
            ("jihtFOCTimk", "Andeka"), ("N8aIuEqojJg", "Pau"), ("Wa9Fv-ekIZE", "Saúl")]
VID_TOUR = [("RNQH44-h6KE", "Joseba"), ("ID5qaxEnDOM", "Gorka"), ("FwhzIaoUrL4", "Israel"),
            ("jFuaXrBhoP0", "José"), ("yYWW6c8rmq0", "Rafael"), ("bxUpHmBL904", "Carmen"),
            ("7uoVNWMXzp4", "Alberto"), ("IlAoEyv1iu4", "Carlos")]

ES = dict(
    lang="es", file="index.html", other="en.html", other_label="EN", path="/",
    title="Tignes Training Camp · Camp de esquí de montaña en noviembre",
    desc="Una semana entrenando esquí de montaña como un deportista profesional en Tignes, en noviembre. Semana de competición y semana de ski touring. Priority List 2027 abierta.",
    nav=["El camp", "Incluye", "Semanas", "Opiniones", "Preguntas"],
    ids=["camp", "incluye", "semanas", "opiniones", "preguntas"],
    cta="Priority List 2027",
    kicker="Tignes · Alpes franceses · noviembre 2027",
    h1="¿Te gustaría sentirte más ágil con tus esquís?",
    lead="Vive una experiencia exclusiva con la que llevarás tu rendimiento a otro nivel.",
    cta_main="Entra en la Priority List 2027",
    cta2="Ver las semanas",
    facts=[("2", "semanas en noviembre"), ("6", "noches junto al lago"), ("6-8", "plazas por semana"), ("2021", "primera edición")],
    pillars=[
        ("vuelta", "Potencia tu técnica de skimo como nunca antes", "Mejorarás técnica y físicamente para sentirte más rápido y seguro en la montaña."),
        ("subida", "Entrena como un deportista profesional", "Una semana entrenando como lo haría un deportista de alto nivel. De hecho, compartirás el mismo terreno con ellos."),
        ("cumbres", "Haz que esta sea tu mejor temporada", "Alcanza tu mejor versión deportiva gracias a una semana transformadora."),
    ],
    err_eyebrow="El problema",
    err_h="Para disfrutar de la montaña, tener el material no basta",
    err_p="La mayoría de los esquiadores de montaña que empiezan a salir por su cuenta cometen dos errores garrafales:",
    errors=[("Error 1", "No tener las habilidades físicas para afrontar un determinado reto."),
            ("Error 2", "Olvidar que ser esquiador de montaña va de subir montañas y bajarlas, pero también de gestionar y organizar cada salida y cada entrenamiento.")],
    err_q="¿Vas a permitir que tu forma física y tu técnica sean siempre lo que te limite?",
    story=["Si estás leyendo estas líneas es que te encanta el esquí de montaña y sientes esa punzada que te dice que esto es lo tuyo. Y es que podrías ser un gran esquiador de montaña.",
           "Uno de los buenos. De esos que sobresalen por los resultados o retos que consiguen, pero también por su forma de entrenar y de resolver las zonas más complejas.",
           "Quiero ayudarte a lograrlo. Quiero que vivas una experiencia que te transformará y, sobre todo, que la disfrutes tanto como yo.",
           "Descubre en pleno otoño cómo es por dentro una semana de entrenamiento y convivencia con otros deportistas. Empezarás la temporada como un profesional, esquiando antes que nunca."],
    yes_h="Y sí, esto es así",
    yes_p="¿De qué te sirve tanta dedicación, priorizar los entrenamientos y gastar dinero en el mejor material, si luego hay situaciones que te sobrepasan y no te dejan disfrutar de este deporte como podrías? Si he dado en el clavo es porque yo también estuve ahí…",
    pablo_eyebrow="Quién te entrena",
    pablo_h="Soy Pablo Ral",
    pablo_lead="Entrenador de deportes de resistencia, especializado en alto rendimiento en esquí de montaña y graduado en Ciencias de la Actividad Física y del Deporte.",
    pablo=["Director técnico y entrenador de la selección chilena de skimo.",
           "Trabaja con deportistas del circuito ISMF World Cup y ha participado en la preparación de un atleta para los Juegos Olímpicos de Invierno de Milano-Cortina 2026, donde el skimo debutó como deporte olímpico.",
           "Ha competido en Pierra Menta, Trofeo Mezzalama y Tour du Rutor. Campeón de España de relevos de skimo (2021 y 2022) y subcampeón de España de sprint (2024).",
           "Desde 2018 divulga entrenamiento y skimo en redes, donde ha creado el mayor canal de YouTube en español sobre esquí de montaña."],
    pablo_end="En 2021 nació el Tignes SKIMO Training Camp, que ya va por su sexta edición y ha reunido a deportistas de distintos países. Muchos han transformado su forma de entender el esquí de montaña y han llevado su rendimiento a otro nivel disfrutando del proceso.",
    what_eyebrow="El camp",
    what_h="¿En qué consiste?",
    what=["Es una experiencia transformadora que te hará descubrirte y explorar tus límites, y subir al siguiente nivel en rendimiento y eficiencia en el mejor deporte del mundo.",
          "Vivirás una semana rodeado de personas tan apasionadas de este deporte como tú: el sitio donde la pasión se mezcla con la ilusión y las ganas de superarse cada día un poco más.",
          "Aprende a entrenar y a mejorar tus habilidades, y descubre lo que se siente cuando tu única preocupación es sacar buenas sesiones y divertirte. Nadie sale de esta semana siendo el mismo que llegó."],
    what_quote="Desafía a tu mente y a tu cuerpo.",
    band_h="Trae las tablas enceradas. Del resto nos encargamos nosotros.",
    band_p="Nos ocupamos de todos los detalles para que solo tengas que aprender y disfrutar. Son tus vacaciones y asumimos la responsabilidad de hacerlas inolvidables.",
    inc_eyebrow="Qué incluye",
    inc_h="Todo pensado para que solo entrenes",
    inc=[("6 noches en Tignes", "En un chalet a orillas del lago, con todas las comodidades."),
         ("Todas las comidas a medida", "Alimentación ajustada por un nutricionista a las demandas de una semana tan intensa."),
         ("Trabajo específico en nieve", "Transiciones, eficiencia de movimiento y gestión del esfuerzo en distintos tipos de nieve y pendiente, con análisis técnico."),
         ("Entrenador especializado en skimo", "Feedback continuo en el terreno para pulir cada detalle y aprender un método de entrenamiento probado."),
         ("Sesiones de tarde en sala", "Análisis de vídeo, charlas de entrenamiento y nutrición, taller de material y sesiones de mentalidad."),
         ("Rocódromo, spa, piscina y gimnasio", "Actividades complementarias que unen al grupo y hacen la semana aún más especial."),
         ("Regalos y tests de colaboradores", "Recuerdos del camp de nuestros colaboradores oficiales y productos de última generación para probar."),
         ("Informe de rendimiento personal", "Un plan de mejora detallado a partir de los tests que harás durante la semana, incluido el test incremental.")],
    bonus_tag="Bonus",
    bonus_h="Un año en la comunidad Out Tracker Team",
    bonus_p="Compartirás tus entrenamientos con compañeros que viven la montaña como tú y estarás en contacto con Pablo y el resto de participantes para preguntar dudas de entrenamiento, material o nutrición, cualquier día del año. No te sentirás solo en toda la temporada.",
    price_label="Precio por participante",
    price="2.500 €",
    price_note="Plazas limitadas",
    weeks_eyebrow="Dos semanas, dos enfoques",
    weeks_h="¿Qué semana es la tuya?",
    weeks=[dict(img="glaciar", tag="Semana 1", name="Competición", date="6 – 13 noviembre 2027",
                p="Se centra en mejorar el rendimiento y las habilidades del esquí de montaña de competición.",
                req=["Buen estado de forma y costumbre de entrenar 5-6 días a la semana", "Material de competición: bota, esquís y fijaciones por debajo de 2 kg"]),
           dict(img="travesia", tag="Semana 2", name="Ski Touring", date="14 – 21 noviembre 2027",
                p="Orientada a mejorar el rendimiento físico y la eficiencia en actividades invernales con esquís, con trabajo específico y análisis aplicado.",
                req=["Experiencia previa en esquí de montaña"])],
    week_btn="Me apunto a esta semana",
    watch="Ver vídeo",
    req_h="Requisitos",
    prog_h="Un día en el camp",
    day=[("07:30", "Desayuno"), ("09:00", "Sesión en la nieve"), ("13:00", "Comida"), ("16:00", "Análisis de vídeo"), ("17:00", "Gimnasio, rocódromo o piscina"), ("20:00", "Cena")],
    prog_note="Horario orientativo de la edición 2026. Se adapta a la nieve y al tiempo.",
    rev_eyebrow="Ediciones pasadas",
    rev_h="Lo que piensan los participantes",
    rev_p="Testimonios que van más allá de las palabras y se convierten en una fuente de inspiración.",
    tab_race="Semana Competición", tab_tour="Semana Ski Touring",
    cap_race=["De hacer ski touring a la Copa del Mundo de skimo", "Su enorme progresión en solo un año compitiendo no va solo de técnica",
              "Una semana en la que te das cuenta de todo lo que te falta por aprender", "De ver vídeos de YouTube a vivirlo en primera persona",
              "Nadie le había enseñado esquí de montaña. Todo cambia cuando alguien te corrige", "Desde Canarias, buscando a quien más sabe de esquí de montaña en España"],
    cap_tour=["Es como ir a extraescolares y superar a todos tus compañeros", "Venía a aprender, a disfrutar de unas vacaciones y a asentar unas bases sólidas",
              "Motivado por ser más autónomo al planificar actividades en la montaña", "Descubrió que también se puede mejorar en subida",
              "De tener dudas sobre su forma y el viaje a una semana estupenda", "Quería sentirse más autónoma sobre los esquís",
              "Una semana muy completa en lo técnico y en lo humano", "Pablo tiene el arte de dar con la clave de cada uno"],
    written=[
        ("Joseba", "Ski Touring · 2.ª y 3.ª edición", "Mi objetivo es moverme más rápido por las montañas, y los talleres de técnica junto con los consejos de Pablo han sentado las bases para tener un buen invierno. Para los aficionados al entrenamiento y amantes de la montaña, la semana es una oportunidad única de aprendizaje."),
        ("Pau Font", "Competición · 3.ª edición", "Pablo es una persona muy inspiradora: le apasionan el esquí de montaña y el entrenamiento como a muy pocos. Destacaría los pequeños momentos entre actividades: charlas con el grupo, comidas, sorpresas… y los análisis de vídeo y las reflexiones de cada día antes de dormir."),
        ("Gorka", "Ski Touring · 3.ª edición", "Cada día vas acumulando conocimientos que aplicas, así que cada salida supera a la anterior. Pero, por especial, destacaría la subida a la Grande Motte."),
        ("Montse", "Competición · 3.ª edición", "Me pareció muy profesional y muy bueno explicando cómo mejorar la técnica tanto en subida como en bajada. El día que nos centramos en la técnica de bajada me asombró todo lo que aprendí."),
        ("Alberto", "Másters · 3.ª edición", "Me aportó mucho el enfoque multidisciplinar: técnica de skimo, preparación física, nutrición y seguridad en la nieve. Las fechas, al principio del invierno, son ideales: pude poner en práctica lo aprendido en las siguientes salidas. Muy recomendable."),
        ("Rafael", "Másters · 3.ª edición", "El ambiente fue siempre muy bueno y el equipo, accesible y dispuesto a ayudar. El chalet es un sitio inmejorable, igual que la estación de Tignes. Las actividades en nieve, intensas y duras, pero siempre me sentí acogido."),
        ("Daniel", "Competición · 2.ª y 3.ª edición", "Lo que más me gustó fueron las sesiones de técnica con sus análisis: pude trasladar todo a mi entrenamiento y tuve la mejor temporada de mi vida. Bajo mi punto de vista, el Training Camp no se puede mejorar."),
    ],
    yt_note="Los vídeos se cargan desde YouTube al pulsar.",
    faq_eyebrow="Dudas",
    faq_h="Preguntas frecuentes",
    faq=[("¿Puedo participar si no entreno habitualmente?", "Hay que estar acostumbrado a entrenar 5-6 días a la semana y tener una capacidad cardiorrespiratoria adecuada para la actividad. Si no tienes claro si este es tu sitio, escríbenos y lo valoramos juntos."),
         ("¿Qué material necesito?", "Al inscribirte recibes la lista completa. Es el material habitual para competir o entrenar en invierno, más ropa deportiva para gimnasio y piscina, y material de escalada si lo tienes."),
         ("¿Hay opción de comida vegetariana o vegana?", "Sí. Indícalo al hacer la reserva; lo mismo si tienes alergias o intolerancias."),
         ("¿Las habitaciones son individuales o compartidas?", "Compartidas con otros participantes. Convivir una semana como un equipo es parte de la experiencia."),
         ("¿Ofrecéis servicio de guía de montaña?", "No: es un camp de rendimiento. Cuando el terreno lo requiere, contamos con guías o monitores titulados."),
         ("¿Qué seguridad tendré? ¿Necesito seguro?", "Cada participante es responsable de su material y su seguridad. El seguro de accidentes con rescate en montaña es obligatorio: en Tignes los rescates no son gratuitos."),
         ("¿Qué pasa si no hay nieve esa semana?", "Tignes es de las pocas estaciones donde se esquía desde principios de noviembre, gracias a su altitud y al glaciar de la Grande Motte. Si aun así no hubiera nieve, acordaríamos con los participantes otra fecha o destino."),
         ("¿Cuántos participantes hay por semana?", "Entre 6 y 8, para que el seguimiento sea de verdad individual."),
         ("¿Cómo se llega?", "El aeropuerto más cercano es Ginebra. En noviembre no hay lanzaderas a Tignes: al inscribirte te damos la hora del transfer del grupo antes de que compres el vuelo.")],
    form_eyebrow="Priority List 2027 abierta",
    form_h="Quiero ir al Tignes Training Camp",
    form_p="Rellena el formulario para optar a una plaza en alguna de las dos semanas de noviembre. Te escribiremos antes que a nadie cuando abramos las inscripciones.",
    form_points=["Semana 1 · Competición: 6 – 13 noviembre", "Semana 2 · Ski Touring: 14 – 21 noviembre", "Plazas limitadas: 6-8 por semana", "Incluye un año en la comunidad Out Tracker Team"],
    l_name="Nombre y apellidos", l_email="Correo electrónico", l_phone="Teléfono (WhatsApp)", l_place="País y ciudad",
    l_week="¿Qué semana te interesa?", week_labels=["Semana 1 · Competición", "Semana 2 · Ski Touring", "Aún no lo sé"],
    l_exp="Cuéntanos tu experiencia en esquí de montaña (y en competición, si compites)",
    l_consent="Acepto que el Tignes Training Camp guarde mis datos para contactarme sobre el camp.",
    send="Entrar en la Priority List", sending="Enviando…",
    ok_h="¡Ya estás en la Priority List!", ok_p="Te escribiremos en cuanto abramos las inscripciones de 2027.",
    err="No se ha podido enviar. Prueba de nuevo o usa el formulario de Google:", err_link="abrir formulario",
    lang_value="Español",
    foot="Tignes Training Camp · Tignes, Alpes franceses",
    q_open="«", q_close="»",
)

EN = dict(
    lang="en", file="en.html", other="index.html", other_label="ES", path="/en",
    title="Tignes Training Camp · Ski mountaineering camp in November",
    desc="A week training ski mountaineering like a professional athlete in Tignes, in November. A race week and a ski touring week. Priority List 2027 now open.",
    nav=["The camp", "Included", "Weeks", "Reviews", "FAQ"],
    ids=["camp", "included", "weeks", "reviews", "faq"],
    cta="Priority List 2027",
    kicker="Tignes · French Alps · November 2027",
    h1="Want to feel more agile on your skis?",
    lead="An exclusive experience that will take your performance to the next level.",
    cta_main="Join the Priority List 2027",
    cta2="See the weeks",
    facts=[("2", "weeks in November"), ("6", "nights by the lake"), ("6-8", "places per week"), ("2021", "first edition")],
    pillars=[
        ("vuelta", "Boost your skimo technique like never before", "You will improve technically and physically to feel faster and safer in the mountains."),
        ("subida", "Train like a professional athlete", "A week training the way a top athlete would. In fact, you will share the same terrain with them."),
        ("cumbres", "Make this your best season", "Reach your best athletic self thanks to a transformative week."),
    ],
    err_eyebrow="The problem",
    err_h="To enjoy the mountains, having the gear is not enough",
    err_p="Most ski mountaineers who start going out on their own make two big mistakes:",
    errors=[("Mistake 1", "Not having the physical skills to take on a given challenge."),
            ("Mistake 2", "Forgetting that ski mountaineering is about going up and down mountains, but also about managing and planning every outing and every workout.")],
    err_q="Will you let your fitness and technique always be what holds you back?",
    story=["If you are reading these lines, you love ski mountaineering and feel that pull telling you this is your thing. You could be a great ski mountaineer.",
           "One of the good ones. The kind who stands out for the results and challenges they achieve, but also for how they train and handle the trickiest terrain.",
           "I want to help you get there. I want you to live an experience that will transform you and, above all, to enjoy it as much as I do.",
           "Discover in autumn what a week of training and living with other athletes is like. You will start the season like a pro, skiing earlier than ever."],
    yes_h="And yes, that's how it is",
    yes_p="What is all that dedication for, putting training first and spending on the best gear, if some situations still overwhelm you and stop you enjoying this sport as you could? If that hits home, it's because I've been there too…",
    pablo_eyebrow="Your coach",
    pablo_h="I'm Pablo Ral",
    pablo_lead="Endurance sports coach specialised in high-performance ski mountaineering, with a degree in Physical Activity and Sport Sciences.",
    pablo=["Technical director and coach of the Chilean skimo team.",
           "Works with athletes on the ISMF World Cup circuit and helped prepare an athlete for the Milano-Cortina 2026 Winter Olympics, where skimo made its Olympic debut.",
           "Has raced Pierra Menta, Trofeo Mezzalama and Tour du Rutor. Spanish skimo relay champion (2021 and 2022) and Spanish sprint runner-up (2024).",
           "Since 2018 he has shared training and skimo content online, building the largest Spanish-language YouTube channel on ski mountaineering."],
    pablo_end="The Tignes SKIMO Training Camp was born in 2021. It is now in its sixth edition and has brought together athletes from several countries. Many have changed how they understand ski mountaineering and taken their performance to a new level while enjoying the process.",
    what_eyebrow="The camp",
    what_h="What is it about?",
    what=["A transformative experience that will help you discover yourself, explore your limits and step up in performance and efficiency in the best sport in the world.",
          "You will spend a week surrounded by people as passionate about this sport as you are: a place where passion meets excitement and the drive to improve a little more every day.",
          "Learn how to train and improve your skills, and find out what it feels like when your only concern is nailing your sessions and having fun. Nobody leaves this week the same as they arrived."],
    what_quote="Challenge your mind and your body.",
    band_h="Bring your skis waxed. We take care of the rest.",
    band_p="We handle every detail so you only have to learn and enjoy. It's your holiday, and we take responsibility for making it unforgettable.",
    inc_eyebrow="What's included",
    inc_h="Everything designed so you just train",
    inc=[("6 nights in Tignes", "In a chalet on the shore of the lake, with every comfort."),
         ("All meals, tailored", "Food planned by a nutritionist for the demands of such an intense week."),
         ("Specific work on snow", "Transitions, movement efficiency and pacing on different snow and slopes, with technical analysis."),
         ("Specialist skimo coach", "Constant feedback in the field to polish every detail and learn a proven training method."),
         ("Afternoon sessions indoors", "Video analysis, talks on training and nutrition, a gear workshop and mindset sessions."),
         ("Climbing wall, spa, pool and gym", "Extra activities that bring the group together and make the week even more special."),
         ("Gifts and partner tests", "Camp souvenirs from our official partners and the latest products to try."),
         ("Personal performance report", "A detailed improvement plan based on the tests you do during the week, including the incremental test.")],
    bonus_tag="Bonus",
    bonus_h="One year in the Out Tracker Team community",
    bonus_p="Share your training with people who love the mountains as you do, and stay in touch with Pablo and the other participants to ask about training, gear or nutrition any day of the year. You won't feel alone all season.",
    price_label="Price per participant",
    price="€2,500",
    price_note="Limited places",
    weeks_eyebrow="Two weeks, two focuses",
    weeks_h="Which week is yours?",
    weeks=[dict(img="glaciar", tag="Week 1", name="Racing", date="6 – 13 November 2027",
                p="Focused on improving performance and skills for competitive ski mountaineering.",
                req=["Good fitness and used to training 5-6 days a week", "Race kit: boots, skis and bindings under 2 kg"]),
           dict(img="travesia", tag="Week 2", name="Ski Touring", date="14 – 21 November 2027",
                p="Aimed at improving physical performance and efficiency in winter activities on skis, through specific work and applied analysis.",
                req=["Previous ski mountaineering experience"])],
    week_btn="I want this week",
    watch="Watch video",
    req_h="Requirements",
    prog_h="A day at the camp",
    day=[("07:30", "Breakfast"), ("09:00", "Session on snow"), ("13:00", "Lunch"), ("16:00", "Video analysis"), ("17:00", "Gym, climbing wall or pool"), ("20:00", "Dinner")],
    prog_note="Indicative timetable from the 2026 edition. It adapts to snow and weather.",
    rev_eyebrow="Past editions",
    rev_h="What participants say",
    rev_p="Testimonials that go beyond words and become a real source of inspiration. Videos in Spanish.",
    tab_race="Racing week", tab_tour="Ski Touring week",
    cap_race=["From ski touring to the skimo World Cup", "His huge progress in just one year of racing isn't only about technique",
              "A week when you realise how much you still have to learn", "From watching YouTube videos to living it first-hand",
              "Nobody had taught him ski mountaineering. Everything changes when someone corrects you", "From the Canary Islands, looking for Spain's top skimo expert"],
    cap_tour=["Like extra classes that put you ahead of everyone", "Came to learn, enjoy a holiday and build solid foundations",
              "Motivated to be more independent planning mountain activities", "Found out you can also improve going uphill",
              "From doubts about fitness and travel to a great week", "Wanted to feel more independent on skis",
              "A very complete week, both technically and personally", "Pablo has a knack for finding what works for each person"],
    written=[
        ("Joseba", "Ski Touring · 2nd and 3rd edition", "My goal is to move faster in the mountains, and the technique workshops and Pablo's advice laid the foundations for a good winter. For training enthusiasts and mountain lovers, the week is a unique chance to learn."),
        ("Pau Font", "Racing · 3rd edition", "Pablo is very inspiring: he is passionate about ski mountaineering and training like few people are. I'd highlight the small moments between activities: chats with the group, meals, surprises… and the video analysis and reflections each night before bed."),
        ("Gorka", "Ski Touring · 3rd edition", "Every day you build knowledge you put into practice, so each outing beats the one before. But the climb up the Grande Motte was something special."),
        ("Montse", "Racing · 3rd edition", "Very professional and great at explaining how to improve technique both uphill and downhill. The day we focused on downhill technique, I was amazed by how much I learned."),
        ("Alberto", "Masters · 3rd edition", "The multidisciplinary approach was really valuable: skimo technique, physical preparation, nutrition and snow safety. The dates, at the start of winter, are ideal: I could use what I learned on my next outings. Highly recommended."),
        ("Rafael", "Masters · 3rd edition", "The atmosphere was always great and the team approachable and ready to help. The chalet is unbeatable, and so is Tignes. The days on snow were intense and hard, but I always felt looked after."),
        ("Daniel", "Racing · 2nd and 3rd edition", "What I liked most were the technique sessions and their analysis: I brought it all into my training and had the best season of my life. In my view, the Training Camp can't be improved."),
    ],
    yt_note="Videos load from YouTube when you press play. Testimonials translated from Spanish.",
    faq_eyebrow="Questions",
    faq_h="FAQ",
    faq=[("Can I join if I don't train regularly?", "You need to be used to training 5-6 days a week and have suitable aerobic fitness for the activity. If you're not sure this is for you, write to us and we'll assess it together."),
         ("What gear do I need?", "You get the full list when you sign up. It's your usual race or winter training kit, plus sportswear for the gym and pool, and climbing gear if you have it."),
         ("Is there vegetarian or vegan food?", "Yes. Tell us when you book; the same goes for allergies or intolerances."),
         ("Are rooms single or shared?", "Shared with other participants. Living together as a team for a week is part of the experience."),
         ("Do you offer mountain guiding?", "No: it's a performance camp. When the terrain requires it, we work with certified guides or instructors."),
         ("What about safety? Do I need insurance?", "Each participant is responsible for their own gear and safety. Accident insurance with mountain rescue is mandatory: rescues in Tignes are not free."),
         ("What if there's no snow that week?", "Tignes is one of the few resorts where you can ski from early November, thanks to its altitude and the Grande Motte glacier. If there were still no snow, we'd agree another date or place with participants."),
         ("How many participants per week?", "Between 6 and 8, so coaching is truly individual."),
         ("How do I get there?", "The nearest airport is Geneva. In November there are no shuttles to Tignes: when you sign up we give you the group transfer time before you book your flight.")],
    form_eyebrow="Priority List 2027 now open",
    form_h="I want to join the Tignes Training Camp",
    form_p="Fill in the form to apply for a place in one of the two November weeks. We'll write to you before anyone else when bookings open.",
    form_points=["Week 1 · Racing: 6 – 13 November", "Week 2 · Ski Touring: 14 – 21 November", "Limited places: 6-8 per week", "Includes one year in the Out Tracker Team community"],
    l_name="Full name", l_email="Email", l_phone="Phone (WhatsApp)", l_place="Country and city",
    l_week="Which week are you interested in?", week_labels=["Week 1 · Racing", "Week 2 · Ski Touring", "Not sure yet"],
    l_exp="Tell us about your ski mountaineering experience (and racing, if you race)",
    l_consent="I agree that the Tignes Training Camp may keep my details to contact me about the camp.",
    send="Join the Priority List", sending="Sending…",
    ok_h="You're on the Priority List!", ok_p="We'll write to you as soon as 2027 bookings open.",
    err="It couldn't be sent. Try again or use the Google form:", err_link="open form",
    lang_value="English",
    foot="Tignes Training Camp · Tignes, French Alps",
    q_open="“", q_close="”",
)


def e(s):
    return html.escape(s, quote=True)


def yt(vid, label, img=None, cls="vid"):
    src = f"img/{img}.jpg" if img else f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    return (f'<button class="{cls}" type="button" data-id="{vid}" aria-label="{e(label)}">'
            f'<img src="{src}" alt="" loading="lazy"><span class="play" aria-hidden="true"></span></button>')


def page(t):
    ids = t["ids"]
    fid = ids[-1]  # el formulario va al final; ancla propia
    nav = "".join(f'<a href="#{i}">{e(l)}</a>' for i, l in zip(ids, t["nav"]))
    facts = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in t["facts"])
    pillars = "".join(
        f'<article><img src="img/{img}.jpg" alt="" loading="lazy"><div><span class="n">0{k}</span><h3>{e(h)}</h3><p>{e(p)}</p></div></article>'
        for k, (img, h, p) in enumerate(t["pillars"], 1))
    errors = "".join(f'<div class="err"><span>{e(a)}</span><p>{e(b)}</p></div>' for a, b in t["errors"])
    story = "".join(f"<p>{e(p)}</p>" for p in t["story"])
    pablo = "".join(f"<li>{e(p)}</li>" for p in t["pablo"])
    what = "".join(f"<p>{e(p)}</p>" for p in t["what"])
    inc = "".join(f'<li><span class="n">{k:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for k, (a, b) in enumerate(t["inc"], 1))
    weeks = ""
    for k, w in enumerate(t["weeks"]):
        weeks += (f'<article class="wk">{yt(WEEK_VIDEOS[k], t["watch"] + " · " + w["name"], w["img"], "vid big")}'
                  f'<div class="wkb"><p class="tag">{e(w["tag"])} · {e(w["date"])}</p><h3>{e(w["name"])}</h3><p>{e(w["p"])}</p>'
                  f'<p class="req">{e(t["req_h"])}</p><ul>{"".join(f"<li>{e(r)}</li>" for r in w["req"])}</ul>'
                  f'<a class="btn" href="#form" data-week="{k}">{e(t["week_btn"])}</a></div></article>')
    day = "".join(f"<li><b>{e(h)}</b><span>{e(w)}</span></li>" for h, w in t["day"])
    vids = lambda lst, caps: "".join(
        f'<figure>{yt(v, n + " · " + c)}<figcaption><b>{e(n)}</b>{e(c)}</figcaption></figure>' for (v, n), c in zip(lst, caps))
    written = "".join(
        f'<blockquote><p>{t["q_open"]}{e(q)}{t["q_close"]}</p><cite><b>{e(n)}</b>{e(r)}</cite></blockquote>' for n, r, q in t["written"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    points = "".join(f"<li>{e(p)}</li>" for p in t["form_points"])
    weekopts = "".join(
        f'<label class="opt"><input type="radio" name="{F["week"]}" value="{e(v)}" required><span>{e(l)}</span></label>'
        for v, l in zip(WEEK_VALUES, t["week_labels"]))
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
<meta name="theme-color" content="#111111">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Google+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header id="top"><div class="wrap"><a class="logo" href="{t["file"]}" aria-label="Tignes Training Camp"><b>TTC</b><span>Tignes Training Camp</span></a><nav>{nav}</nav>
<a class="lang" href="{t["other"]}" hreflang="{other_lang}">{t["other_label"]}</a><a class="btn sm" href="#form">{e(t["cta"])}</a></div></header>
<main>
<section class="hero">
<video autoplay muted loop playsinline preload="auto" poster="img/hero-poster.jpg" aria-hidden="true"><source src="video/hero-m.mp4" type="video/mp4" media="(max-width: 800px)"><source src="video/hero.mp4" type="video/mp4"></video>
<div class="shade"></div>
<div class="wrap copy"><p class="kicker">{e(t["kicker"])}</p><h1>{e(t["h1"])}</h1><p class="lead">{e(t["lead"])}</p>
<div class="ctas"><a class="btn" href="#form">{e(t["cta_main"])}</a><a class="btn ghost" href="#{ids[2]}">{e(t["cta2"])}</a></div></div>
<div class="facts"><div class="wrap">{facts}</div></div>
</section>

<section class="pillars"><div class="wrap">{pillars}</div></section>

<section class="dark problem"><div class="wrap">
<p class="eyebrow">{e(t["err_eyebrow"])}</p><h2>{e(t["err_h"])}</h2><p class="sub">{e(t["err_p"])}</p>
<div class="errs">{errors}</div><p class="bigq">{e(t["err_q"])}</p>
<div class="story">{story}</div>
<div class="ctas"><a class="btn" href="#form">{e(t["cta_main"])}</a></div>
</div></section>

<section class="pablo"><div class="wrap">
<div class="yes"><h2>{e(t["yes_h"])}</h2><p>{e(t["yes_p"])}</p></div>
<div class="pb"><figure><img src="img/valle.jpg" alt="" loading="lazy"></figure>
<div><p class="eyebrow">{e(t["pablo_eyebrow"])}</p><h2>{e(t["pablo_h"])}</h2><p class="lead">{e(t["pablo_lead"])}</p><ul class="ticks">{pablo}</ul><p>{e(t["pablo_end"])}</p></div></div>
</div></section>

<section id="{ids[0]}" class="what"><div class="wrap">
<div><p class="eyebrow">{e(t["what_eyebrow"])}</p><h2>{e(t["what_h"])}</h2><p class="pull">{e(t["what_quote"])}</p></div>
<div>{what}</div>
</div></section>

<section class="band"><img src="img/panorama.jpg" alt="" loading="lazy"><div class="shade"></div><div class="wrap"><h2>{e(t["band_h"])}</h2><p>{e(t["band_p"])}</p></div></section>

<section id="{ids[1]}" class="inc"><div class="wrap">
<div class="ih"><p class="eyebrow">{e(t["inc_eyebrow"])}</p><h2>{e(t["inc_h"])}</h2></div>
<ol class="incl">{inc}</ol>
<div class="offer">
<div class="bonus"><span class="pill">{e(t["bonus_tag"])}</span><h3>{e(t["bonus_h"])}</h3><p>{e(t["bonus_p"])}</p></div>
<div class="price"><p>{e(t["price_label"])}</p><b>{e(t["price"])}</b><span>{e(t["price_note"])}</span><a class="btn" href="#form">{e(t["cta_main"])}</a></div>
</div>
</div></section>

<section id="{ids[2]}" class="weeks"><div class="wrap">
<p class="eyebrow">{e(t["weeks_eyebrow"])}</p><h2>{e(t["weeks_h"])}</h2>
<div class="wks">{weeks}</div>
<div class="dayrow"><h3>{e(t["prog_h"])}</h3><ol class="day">{day}</ol><p class="note">{e(t["prog_note"])}</p></div>
</div></section>

<section id="{ids[3]}" class="dark reviews"><div class="wrap">
<p class="eyebrow">{e(t["rev_eyebrow"])}</p><h2>{e(t["rev_h"])}</h2><p class="sub">{e(t["rev_p"])}</p>
<div class="tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-tab="race">{e(t["tab_race"])}</button><button type="button" role="tab" aria-selected="false" data-tab="tour">{e(t["tab_tour"])}</button></div>
<div class="vids" data-panel="race">{vids(VID_RACE, t["cap_race"])}</div>
<div class="vids" data-panel="tour" hidden>{vids(VID_TOUR, t["cap_tour"])}</div>
<div class="written">{written}</div>
<p class="note">{e(t["yt_note"])}</p>
</div></section>

<section id="{ids[4]}" class="faq"><div class="wrap">
<div><p class="eyebrow">{e(t["faq_eyebrow"])}</p><h2>{e(t["faq_h"])}</h2></div><div>{faq}</div>
</div></section>

<section id="form" class="join"><img src="img/hero.jpg" alt="" loading="lazy"><div class="shade"></div><div class="wrap">
<div class="jt"><p class="eyebrow">{e(t["form_eyebrow"])}</p><h2>{e(t["form_h"])}</h2><p>{e(t["form_p"])}</p><ul class="ticks">{points}</ul>
<p class="pr"><span>{e(t["price_label"])}</span><b>{e(t["price"])}</b></p></div>
<form class="card" id="pl" action="{FORM}/formResponse" method="POST" data-sending="{e(t["sending"])}">
<label>{e(t["l_name"])}<input name="{F["name"]}" autocomplete="name" required></label>
<label>{e(t["l_email"])}<input type="email" name="{F["email"]}" autocomplete="email" required></label>
<div class="two"><label>{e(t["l_phone"])}<input type="tel" name="{F["phone"]}" autocomplete="tel" required></label>
<label>{e(t["l_place"])}<input name="{F["place"]}" autocomplete="country-name"></label></div>
<fieldset><legend>{e(t["l_week"])}</legend><div class="opts">{weekopts}</div></fieldset>
<label>{e(t["l_exp"])}<textarea name="{F["exp"]}" rows="4"></textarea></label>
<input type="hidden" name="{F["lang"]}" value="{e(t["lang_value"])}">
<label class="check"><input type="checkbox" name="{F["consent"]}" value="{e(CONSENT_VALUE)}" required><span>{e(t["l_consent"])}</span></label>
<button class="btn full" type="submit">{e(t["send"])}</button>
<p class="fail" hidden>{e(t["err"])} <a href="{FORM}/viewform" target="_blank" rel="noopener">{e(t["err_link"])}</a></p>
<div class="done" hidden><h3>{e(t["ok_h"])}</h3><p>{e(t["ok_p"])}</p></div>
</form>
</div></section>
</main>
<footer><div class="wrap"><span class="logo"><b>TTC</b></span><span>{e(t["foot"])}</span>
<span><a href="https://www.instagram.com/pabloral98/">Instagram</a> · <a href="https://www.youtube.com/@PabloRAL">YouTube</a> · <a href="{t["other"]}">{"English" if t["lang"] == "es" else "Español"}</a></span></div></footer>
<script src="site.js"></script>
</body>
</html>
'''


(ROOT / "index.html").write_text(page(ES), encoding="utf-8")
(ROOT / "en.html").write_text(page(EN), encoding="utf-8")
print("ok")
