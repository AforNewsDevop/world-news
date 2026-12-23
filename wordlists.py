# wordlists.py
# The words that decide where each story goes. Edit these lists freely: if a story lands
# in the wrong tab, add a word to the right list, save, and run  python group_news.py  again.
# (Plurals such as "Kenyans" or "wars" are matched automatically.)

# ---------- Sport, entertainment and weather: removed from the app ----------
# Stories whose HEADLINE contains one of these are removed
NOISE_IN_TITLE = [
    "football", "footballer", "soccer", "tennis", "golf", "olympic", "olympics", "world cup",
    "boxing", "ufc", "tour de france", "transfer window", "box office", "album", "grammy",
    "grammys", "oscars", "oscar", "bafta", "emmys", "eurovision", "celebrity", "love island",
    "strictly come dancing", "red carpet", "film review", "best films", "playoff", "playoffs",
    "advert", "recipe", "recipes", "horoscope", "crossword", "wordle", "tv review",
    "weather", "forecast", "met office", "solstice", "optical illusion",
]
# Words that give away sport or celebrity news wherever they appear (headline or description)
NOISE_ANYWHERE = [
    "cricket", "rugby", "premier league", "champions league", "fa cup", "nba", "nfl", "nhl",
    "mlb", "formula 1", "grand prix", "wimbledon", "wicket", "wickets", "innings", "batsman",
    "bowling", "goalkeeper", "midfielder", "relegation", "t20", "singer", "rapper",
    "actress", "pop star", "super league", "basketball", "euroleague", "volleyball",
    "handball", "olympiacos", "olympiakos", "panathinaikos", "paok", "apoel", "omonia",
    "anorthosis", "league match", "kick-off", "la liga", "serie a", "bundesliga", "ligue 1",
    "hat-trick", "10-man", "extra time", "penalty shootout", "cinema",
    "film festival", "brain teaser",
]

# ---------- Which tab does a story belong to? ----------
# Each story goes to exactly ONE tab. Scoring, per story:
#   a STRONG word (a place, an institution, a topic) in the headline = 3 points
#   a WEAK word (a nationality such as "Chinese") in the headline = 1 point
#   a strong word in the description = 1 point
# The tab with the most points wins. On a tie, the tab that comes EARLIER in TAB_ORDER wins.
TAB_ORDER = ["Cyprus", "Greece", "Wars", "Economy", "Science", "Global Politics",
             "Middle East", "UK", "Europe", "America", "Asia", "Africa"]
# If no tab scores anything, the story falls back on the section its outlet filed it under.

# When two of these regions score almost equally, the story is about both: Global Politics
REGION_TABS = ["Middle East", "UK", "Europe", "America", "Asia", "Africa"]

# Wars words count 4 points in a headline, so that fighting beats geography
TITLE_POINTS = {"Wars": 4}

TAB_WORDS = {
    "Cyprus": [
        "cyprus", "cypriot", "cypriots", "nicosia", "limassol", "larnaca", "paphos", "pafos",
        "famagusta", "kyrenia", "ayia napa", "protaras", "troodos", "akrotiri", "dhekelia",
        "green line", "turkish cypriot",
    ],
    "Greece": [
        "greece", "greek", "greeks", "hellenic", "athens", "thessaloniki", "crete", "aegean",
        "piraeus", "rhodes", "corfu", "santorini", "mykonos", "ionian", "attica", "patras",
        "heraklion", "volos", "larissa", "kalamata", "ioannina", "evros", "lesbos", "chios",
        "samos",
    ],
    "Wars": [
        "war", "wars", "warfare", "missile", "missiles", "drone", "drones", "airstrike",
        "airstrikes", "air strike", "air strikes", "strikes on", "strike on", "strikes kill",
        "strike kills", "strikes hit", "israeli strike", "russian strike", "ukrainian strike",
        "shelling", "shelled", "ceasefire", "cease-fire", "truce", "offensive", "invasion",
        "invaded", "troops", "soldiers", "frontline", "front line", "hostage", "hostages",
        "bombing", "bombed", "idf", "ukraine", "ukrainian", "kyiv", "militants", "rebels",
        "insurgents", "jihadist", "jihadists", "battlefield", "artillery", "rsf",
    ],
    "Economy": [
        "economy", "economic", "economists", "inflation", "interest rate", "interest rates",
        "rate cut", "rate cuts", "rate hike", "rate hikes", "central bank", "gdp", "tariff",
        "tariffs", "trade war", "trade deal", "recession", "stock market", "stock markets",
        "stocks", "wall street", "share price", "bank of england", "bank of japan",
        "federal reserve", "ecb", "imf", "world bank", "oil price", "oil prices",
        "unemployment", "jobs report", "budget", "bitcoin", "crypto", "currency", "dollar",
        "eurozone", "profit", "profits", "earnings", "retail sales", "cost of living",
        "wages", "debt", "deficit", "mortgage", "mortgages", "housing market", "bankruptcy",
        "liquidation", "layoffs", "takeover", "merger", "investors", "investment", "exports",
        "imports", "supply chain", "business", "businesses", "borrowing", "opec", "banks",
        "banking", "payments", "lender", "lenders", "tourism", "tourists", "airline",
        "airlines", "flights cancelled",
    ],
    "Science": [
        "scientists", "scientist", "researchers", "study", "studies", "nasa", "spacex",
        "space", "asteroid", "planet", "planets", "astronomers", "telescope", "galaxy",
        "climate", "species", "fossil", "fossils", "dinosaur", "vaccine", "vaccines", "cancer",
        "physics", "quantum", "genome", "dna", "artificial intelligence", "disease", "virus",
        "outbreak", "mars", "moon", "rocket", "satellite", "evolution", "biodiversity",
        "extinction", "glacier", "emissions", "carbon", "ancient", "archaeologists",
        "archaeology", "nanotechnology", "chemistry", "biology", "genetic", "brain",
        "equinox", "eclipse", "meteor", "comet", "aurora", "coronavirus", "mers", "pandemic",
        "epidemic", "openai", "chatbot",
    ],
    "Global Politics": [
        "united nations", "security council", "general assembly", "g7", "g20", "brics",
        "summit", "sanctions", "treaty", "diplomat", "diplomats", "diplomacy",
        "world leaders", "secretary-general", "international criminal court", "world court",
        "refugees", "asylum", "foreign minister", "foreign ministers", "envoy", "negotiations",
        "arms control", "peace talks", "peace deal", "peace plan", "trade talks",
        "nuclear talks", "nuclear deal", "bilateral", "ambassador", "ambassadors", "embassy",
        "nato",
    ],
    "Middle East": [
        "israel", "gaza", "palestine", "west bank", "lebanon", "beirut", "syria", "damascus",
        "iran", "tehran", "iraq", "baghdad", "yemen", "saudi", "saudi arabia", "riyadh",
        "emirates", "dubai", "abu dhabi", "qatar", "doha", "kuwait", "bahrain", "oman",
        "jordan", "amman", "jerusalem", "tel aviv", "ramallah", "middle east", "persian gulf",
        "gulf states", "strait of hormuz", "red sea", "kurdistan", "arab league", "unifil",
        "hezbollah", "hamas", "houthi", "houthis",
    ],
    "UK": [
        "britain", "england", "scotland", "wales", "northern ireland", "london", "westminster",
        "downing street", "nhs", "house of lords", "house of commons", "mps", "tory", "tories",
        "holyrood", "king charles", "buckingham palace", "whitehall", "nottingham",
        "manchester", "birmingham", "leeds", "liverpool", "glasgow", "edinburgh", "cardiff",
        "belfast", "derry", "londonderry", "bristol", "sheffield", "newcastle", "leicester",
        "brighton", "southampton", "norwich", "oxford", "cambridge", "stormont",
        "scotland yard", "met police", "metropolitan police", "ofsted", "ofcom", "hmrc",
    ],
    "Europe": [
        "europe", "brussels", "france", "paris", "germany", "berlin", "italy", "rome", "spain",
        "madrid", "poland", "warsaw", "netherlands", "belgium", "sweden", "norway", "finland",
        "denmark", "austria", "switzerland", "portugal", "hungary", "budapest", "romania",
        "bulgaria", "czech", "slovakia", "croatia", "serbia", "ireland", "dublin", "lampedusa",
        "macron", "european commission", "european parliament", "schengen", "baltic",
        "balkans", "vienna", "stockholm", "oslo", "helsinki", "copenhagen", "lisbon",
        "lithuania", "latvia", "estonia", "belarus", "moldova", "albania", "slovenia",
        "luxembourg", "iceland", "malta", "kosovo", "montenegro", "north macedonia", "bosnia",
        "turkey", "türkiye", "ankara", "erdogan", "russia", "moscow", "kremlin", "putin",
        "black sea", "afd", "saxony", "bavaria", "bundestag", "bundesrat", "hamburg", "munich",
        "cologne", "frankfurt", "elysee", "florence", "milan", "naples", "turin", "venice",
        "bologna", "sicily", "sardinia", "tuscany", "barcelona", "seville", "valencia",
        "deutsche bahn", "autobahn",
    ],
    "America": [
        "america", "united states", "washington", "white house", "pentagon", "trump", "biden",
        "republican", "republicans", "democrats", "us congress", "capitol hill", "texas",
        "california", "florida", "new york", "nyc", "manhattan", "chicago", "los angeles",
        "canada", "ottawa", "mexico", "brazil", "argentina", "venezuela", "colombia", "cuba",
        "chile", "peru", "ecuador", "bolivia", "panama", "latin america", "caribbean", "haiti",
        "fbi", "cia", "silicon valley", "tulum", "cancun", "vance", "rio", "rio de janeiro",
        "sao paulo", "brasilia", "bogota", "lima", "santiago", "buenos aires", "caracas",
        "havana", "montevideo", "quito",
    ],
    "Asia": [
        "china", "beijing", "japan", "tokyo", "india", "delhi", "mumbai", "pakistan", "korea",
        "seoul", "pyongyang", "philippines", "manila", "indonesia", "jakarta", "taiwan",
        "taipei", "vietnam", "thailand", "bangkok", "myanmar", "bangladesh", "dhaka",
        "singapore", "malaysia", "kuala lumpur", "hong kong", "afghanistan", "taliban", "kabul",
        "sri lanka", "nepal", "cambodia", "mongolia", "asia", "kazakhstan", "uzbekistan",
        "kashmir", "tibet", "xinjiang", "australia", "new zealand", "bengal", "islamabad",
        "hanoi", "colombo", "kathmandu", "south china sea", "asia-pacific", "qantas",
    ],
    "Africa": [
        "africa", "nigeria", "kenya", "ethiopia", "south africa", "sudan", "south sudan",
        "congo", "ghana", "somalia", "uganda", "tanzania", "mali", "niger", "burkina faso",
        "sahel", "mozambique", "zimbabwe", "zambia", "libya", "morocco", "algeria", "tunisia",
        "senegal", "cameroon", "rwanda", "angola", "namibia", "madagascar", "mauritius",
        "egypt", "cairo", "addis ababa", "nairobi", "lagos", "johannesburg", "pretoria",
        "ivory coast", "eritrea", "gabon", "malawi", "botswana", "khartoum", "mogadishu",
        "kampala", "kinshasa", "dakar", "abuja", "accra", "harare", "lusaka",
    ],
}

# WEAK words: nationalities. They count only 1 point, even in a headline, so that
# "Chinese chef remembered at NYC memorial" goes to America, not to Asia.
TAB_WEAK_WORDS = {
    "Cyprus": [],
    "Greece": [],
    "Middle East": [
        "israeli", "israelis", "palestinian", "palestinians", "lebanese", "syrian", "iranian",
        "iraqi", "yemeni", "jordanian", "kurdish", "arab", "arabs", "emirati", "qatari",
    ],
    "UK": ["british", "scottish", "welsh", "english"],
    "Europe": [
        "european", "french", "german", "italian", "spanish", "polish", "dutch", "belgian",
        "swedish", "norwegian", "finnish", "danish", "austrian", "swiss", "portuguese",
        "hungarian", "irish", "lithuanian", "romanian", "bulgarian", "turkish", "russian",
        "belarusian",
    ],
    "America": ["american", "americans", "canadian", "mexican", "brazilian", "venezuelan",
                "cuban", "chilean", "colombian", "argentine"],
    "Asia": [
        "chinese", "japanese", "indian", "pakistani", "korean", "philippine", "indonesian",
        "malaysian", "thai", "vietnamese", "filipino", "bangladeshi", "afghan", "nepali",
        "australian", "singaporean", "taiwanese", "mongolian", "kazakh", "asian",
    ],
    "Africa": [
        "african", "nigerian", "kenyan", "ethiopian", "sudanese", "egyptian", "somali",
        "ugandan", "tanzanian", "ghanaian", "zimbabwean", "moroccan", "algerian", "tunisian",
        "libyan", "senegalese", "rwandan", "congolese", "malian", "chad",
    ],
}

# Short abbreviations are matched in CAPITAL letters only (so the word "us" is ignored)
TAB_ACRONYMS = {
    "Economy": ["Fed"],
    "Science": ["AI"],
    "Middle East": ["UAE"],
    "UK": ["UK"],
    "Europe": ["EU"],
    "America": ["US", "U.S.", "USA"],
    "Global Politics": ["UN", "U.N.", "WTO", "ICC", "ICJ"],
}

# ---------- EXTRA WORDS ----------
NOISE_IN_TITLE += ["cbs weekend news", "cbs evening news", "cbs mornings", "60 minutes"]
TAB_WORDS["America"] += ["us senate", "senate republicans", "senate democrats", "defense bill",
                         "ndaa", "memphis", "atlanta", "boston", "philadelphia", "seattle",
                         "denver", "detroit", "houston", "dallas", "miami", "phoenix",
                         "las vegas", "san francisco", "new orleans", "minneapolis"]
TAB_WORDS["Europe"] += ["vatican", "sistine"]

# "offensive" also describes political attacks, so only the military meanings stay in Wars
TAB_WORDS["Wars"] = [word for word in TAB_WORDS["Wars"] if word != "offensive"]
TAB_WORDS["Wars"] += ["ground offensive", "military offensive", "major offensive"]

NOISE_IN_TITLE += ["hollywood", "film", "films", "movie", "movies", "supermoon", "full moon"]
TAB_ACRONYMS["UK"] += ["U.K."]