"""
Pull design-related keywords out of a bio.

How it works:
  VOCAB maps one tidy keyword to the different ways people write it.
  Every pattern is matched case-insensitively on whole words, so
    "UX/UI designer", "user experience design"  -> "ux design"
    "Arduino"                                    -> "arduino"
  The vocabulary was built by reading every bio in data/clean/alums.json,
  so add patterns here when new bios use new wording.

Example:
  extract_keywords("Andrés is an Industrial Design Engineer ... UX/UI design ... prototyping")
  -> ["industrial design", "engineering", "ux design", "ui design", "prototyping"]
"""
import re

# Mentions of the school's own name are not a skill: remove them first,
# otherwise nearly every bio would get "interaction design".
SCHOOL_NAMES = re.compile(
  r"interaction design programm?e?|institute (of|for) interaction design|idp programm?e?",
  re.IGNORECASE,
)

# keyword -> list of regex alternatives (lower case; (?-i:...) = case-sensitive)
VOCAB = {
  # --- design disciplines ---
  "interaction design": [r"interaction design(ers?)?", r"interaction (& |and )?(user experience|service) design"],
  "service design": [r"service design(ers?)?", r"service (and|&) (user experience|interaction) design"],
  "ux design": [r"ux(/ui)? design(ers?)?", r"ux and service design", r"user experiences?( design(ers?)?)?", r"ux design lead"],
  "ui design": [r"ui design", r"ux/ui", r"interface design"],
  "product design": [r"product design(ers?)?", r"digital product design"],
  "industrial design": [r"industrial design(ers?)?", r"industrial design engineer(ing)?"],
  "graphic design": [r"graphic design(ers?)?"],
  "communication design": [r"communication design(ers?)?"],
  "visual design": [r"visual design(ers?)?"],
  "experience design": [r"(?<!user )experience design(ers?)?", r"(?<!user )experience design leader"],
  "customer experience": [r"customer experiences?", r"(?-i:CX) design"],
  "exhibition design": [r"exhibition design(ers?)?", r"exhibits?"],
  "spatial design": [r"spatial design", r"space design", r"spatial interactions?", r"interactive spaces"],
  "game design": [r"game design", r"video game"],
  "speculative design": [r"speculative design", r"critical speculation", r"critical design(?! thinking)"],
  "web design": [r"web design(ers?)?", r"web application design", r"crafting websites"],
  "editorial design": [r"editorial (design|layouts)"],
  "interior design": [r"interior design", r"interior of"],
  "design systems": [r"design systems?"],
  "systems design": [r"systems?[- ]thinking", r"systems? design", r"designing systems", r"systems change", r"complex systems"],
  "branding": [r"branding", r"brand identit(y|ies)", r"brand experience", r"visual identit(y|ies)"],
  "human-centred design": [r"(human|people|user)[- ]cent(er|re)d", r"people-first"],
  "life-centred design": [r"life[- ]cent(er|re)d", r"more-than-human"],
  "regenerative design": [r"regenerative (design|futures)", r"regenerating"],
  "inclusive design": [r"inclusive design", r"inclusive"],
  "accessibility": [r"accessibility"],
  "participatory design": [r"participatory", r"co-?creat(e|ion|ed)", r"community-(based|centric|led)"],
  "biomimicry": [r"biomimicry", r"bioinspired", r"inspired by nature", r"bird-inspired"],
  "design thinking": [r"design thinking"],
  "design research": [r"design research(ers?)?"],
  "user research": [r"user research(ers?)?", r"ux research"],
  "ethnographic research": [r"ethnograph(y|ic)"],
  "qualitative research": [r"qualitative"],
  "design sprints": [r"design sprints?", r"sprints"],
  "strategy": [r"strateg(y|ies|ist|ists)", r"strategic design"],
  "behaviour change": [r"behaviou?r change", r"behaviou?ral (shifts|insights)"],
  "storytelling": [r"storytelling", r"narratives?", r"world-building"],
  "futures & foresight": [r"futures", r"future[- ]?casting", r"futurist", r"future thinking", r"foresight", r"near-future"],
  "prototyping": [r"prototyp(e|es|ing|ed)"],
  "workshop facilitation": [r"facilitat(ion|ing|e)", r"workshops?"],
  "design leadership": [r"design (leaders?|lead|director)", r"creative director", r"led design", r"leads the design", r"head of design", r"creative leadership"],

  # --- technology & tools ---
  "creative technology": [r"creative technolog(y|ist|ists)", r"design technologists?", r"frugal technologists?", r"technologists?"],
  "creative coding": [r"creative cod(ing|er)", r"creative computation"],
  "programming": [r"programming", r"software development", r"code as his hammer"],
  "web development": [r"web development", r"web designer and developer"],
  "physical computing": [r"physical computing"],
  "hardware & electronics": [r"hardware", r"electronics?", r"sensors?", r"electric(al)? engineering"],
  "arduino": [r"arduino"],
  "physical-digital": [r"physical[ +-]+digital", r"physical and digital", r"digital and physical", r"physical to the digital", r"digital, physical", r"digital and the physical", r"physical design"],
  "tangible interfaces": [r"tangible (interaction|user interfaces?|interfaces?)", r"tangibility", r"screenless", r"beyond screens", r"don't pull people into screens"],
  "embodiment": [r"embodi(ment|ed)", r"body-based", r"somatic"],
  "immersive experiences": [r"immersive"],
  "installations": [r"installations?", r"interactive art"],
  "ar / vr": [r"mixed reality", r"augmented reality", r"virtual reality", r"(?-i:AR)", r"(?-i:VR)"],
  "ai": [r"(?-i:AI)", r"artificial intelligence", r"ai-driven", r"agentic", r"large language models", r"intelligent (systems|machines|hardware)"],
  "machine learning": [r"machine learning", r"ml4a"],
  "conversational interfaces": [r"conversational", r"voice assistant", r"chatbot"],
  "iot": [r"internet of things", r"(?-i:IoT)", r"connected (devices|public services)", r"networked technologies"],
  "robotics": [r"robot(s|ics|ic|axi)?"],
  "hci": [r"human[- ]computer interaction", r"(?-i:HCI)", r"human-machine interfaces", r"human-ai interaction"],
  "spatial computing": [r"spatial computing", r"telepresence", r"embodied computing"],
  "wearables": [r"wearables?"],
  "mobile": [r"mobile app", r"mobile financial", r"iphone app", r"apps?"],
  "3d modelling": [r"3d model(l)?ing"],
  "digital fabrication": [r"digital fabrication", r"fabrication"],
  "data visualisation": [r"data visuali[sz]ation", r"storytelling through data", r"statistical modell?ing"],
  "blockchain": [r"blockchain", r"(?-i:NFT)"],
  "biotech": [r"biotechnolog(y|ies)", r"biological matter"],
  "open source": [r"open[- ]source"],
  "enterprise software": [r"enterprise( and b2b)? software", r"(?-i:B2B)", r"(?-i:SaaS)"],
  "digital transformation": [r"digital transformations?"],

  # --- domains & specialisations ---
  "healthcare": [r"(?<!holistic )(?<!mental )health(care|-tech| tech)?", r"medical", r"medicine", r"pharma(ceutical)?s?", r"life sciences"],
  "mental health": [r"mental (health|well-being)"],
  "education": [r"(?<!by )(?<!level )education(al)?", r"edtech", r"learning (platforms?|experiences?|and reflection)", r"embodied learning", r"interactive learning"],
  "finance": [r"fintech", r"finance", r"financial (services|inclusion|operations)", r"banking", r"insurance"],
  "social impact": [r"social impact", r"socially impactful", r"social (entrepreneur|innovation|sector|causes|advocacy|security|projects)", r"non-?profit", r"(?-i:NGOs?)", r"humanitarian", r"impact-design"],
  "public sector & policy": [r"public policy", r"policy[- ]making", r"legible policy", r"public (services|benefits|sector)", r"government (partnerships|agencies)"],
  "sustainability": [r"sustainab(le|ility)", r"circularity", r"decarboni[sz]e", r"sustainable computing"],
  "climate & environment": [r"climate(?! executive)", r"environmental"],
  "agriculture": [r"agricultur(e|al)", r"agroforestry", r"farmers", r"farming"],
  "nature & ecology": [r"ecolog(y|ical)", r"ecosystems of the planet", r"nature", r"biology"],
  "mobility & transport": [r"mobility", r"transportation", r"transit", r"aviation", r"aircraft", r"in-car"],
  "museums & culture": [r"museums?", r"exhibitions?", r"cultural (objects|and public projects)"],
  "cities & urban design": [r"urban (design|planning|context)", r"(about|within) cities"],
  "architecture": [r"architect(ure|s|ural)?(?! a\b)"],
  "retail & fashion": [r"retail", r"fashion", r"visual merchandising", r"online stores", r"marketplace"],
  "logistics": [r"logistics", r"supply chain"],
  "play": [r"playful", r"play[- ]based", r"(learning through|invite|redefine|ritual,) play", r"play experiences"],
  "privacy & ethics": [r"privacy", r"ethic(s|al)", r"responsible (ai|innovation|adoption|outcomes)"],
  "innovation": [r"innovation"],

  # --- roles & backgrounds ---
  "research": [r"researchers?", r"research director"],
  "engineering": [r"engineer(s|ing)?(?! dance)"],
  "computer science": [r"computer science", r"computing science", r"information science"],
  "psychology": [r"psycholog(y|ical)", r"cognitive science"],
  "social sciences": [r"sociology", r"anthropology", r"development studies"],
  "entrepreneurship": [r"entrepreneur(s|ship|ial)?", r"co-?found(ed|er|ers|ing)", r"founder", r"founding", r"start-?ups?"],
  "consulting": [r"consult(ing|ant|ants|ancy)"],
  "product management": [r"product manag(er|ement)", r"product leadership", r"(?-i:PM)"],
  "project management": [r"project manag(er|ement)"],
  "teaching": [r"educators?", r"lecturer", r"teach(es|ing)?", r"taught (a|at|courses|postgraduate|workshops)", r"instructor", r"tutoring", r"guest lecturer"],
  "mentoring": [r"mentor(s|ing|ship)?"],
  "writing": [r"writer", r"writing", r"journalist", r"co-?authored", r"book"],

  # --- creative practice & interests ---
  "art": [r"(?<!school of )art", r"(?<!school of the )arts", r"artists?", r"artistic", r"fine arts", r"art curator", r"new media"],
  "art history": [r"art history", r"renaissance art"],
  "sculpture": [r"sculpture"],
  "illustration": [r"illustrat(ion|or|ors|ing)"],
  "photography": [r"photograph(y|er|ers|ic)(?! gallery)", r"photos", r"image-making"],
  "film & video": [r"film(making|maker)?s?", r"documentary", r"video(grapher)?s?(?! games?)", r"audiovisual", r"cinema"],
  "animation": [r"animation"],
  "music": [r"music(ian)?", r"compos(er|ers|ition)", r"piano", r"saxophone", r"bass"],
  "sound & audio": [r"audio", r"sound"],
  "dance": [r"danc(e|er|ing)", r"ballet", r"bachata"],
  "making & materials": [r"makers?(?! faire)", r"tinker(s|ing)?", r"woodworking", r"metalwork", r"(?-i:DIY)", r"hands-on", r"polymer clay", r"materials", r"passion for making"],
  "games": [r"gamer", r"gaming", r"games"],
  "history & archaeology": [r"history enthusiast", r"archaeology", r"medieval", r"ancient past"],
  "food & cooking": [r"cook(ing|s)?", r"baking", r"foodie", r"italian food"],
  "sports": [r"football", r"soccer", r"badminton", r"boxing", r"martial arts", r"table tennis", r"athlete", r"working out", r"bike ride"],
  "outdoors": [r"hik(e|ing)", r"trekking", r"camping", r"mountains"],
  "travel": [r"travel(l)?(ing|s)?", r"exploring new cities"],
  "wellbeing": [r"well-?being", r"yoga", r"meditation", r"holistic health"],
  "languages": [r"languages"],
}

# compile each keyword into one regex: \b(alt1|alt2|...)\b
PATTERNS = {
  key: re.compile(r"(?<![\w-])(?:" + "|".join(alts) + r")(?![\w-])", re.IGNORECASE)
  for key, alts in VOCAB.items()
}


def extract_keywords(text):
  """
  Return the keywords found in `text`, ordered by where they first appear.
  None in -> None out (no bio means unknown, not "no keywords").
  """
  if text is None:
    return None
  text = SCHOOL_NAMES.sub(" ", text)
  found = []
  for key, pattern in PATTERNS.items():
    match = pattern.search(text)
    if match:
      found.append((match.start(), key))
  # earliest mention first, so the list reads like the bio
  return [key for _, key in sorted(found)]
