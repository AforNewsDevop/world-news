# sources.py
# Your list of news sources. To add a news outlet, add one line to SOURCES.
# Each line is:  (outlet name, tab hint, feed address)
# The "tab hint" is only used when the words of a story give no clue where it belongs.

SOURCES = [
    # ---- Global Politics (general world news) ----
    ("BBC News", "Global Politics", "https://feeds.bbci.co.uk/news/world/rss.xml"),
    ("The Guardian", "Global Politics", "https://www.theguardian.com/world/rss"),
    ("Al Jazeera", "Global Politics", "https://www.aljazeera.com/xml/rss/all.xml"),
    ("Deutsche Welle", "Global Politics", "https://rss.dw.com/rdf/rss-en-all"),
    ("France 24", "Global Politics", "https://www.france24.com/en/rss"),
    ("NPR", "Global Politics", "https://feeds.npr.org/1004/rss.xml"),

    # ---- Economy ----
    ("BBC News", "Economy", "https://feeds.bbci.co.uk/news/business/rss.xml"),
    ("The Guardian", "UK", "https://www.theguardian.com/uk/business/rss"),
    ("CNBC", "Economy", "https://www.cnbc.com/id/20910258/device/rss/rss.html"),
    ("NPR", "Economy", "https://feeds.npr.org/1017/rss.xml"),

    # ---- Wars ----
    ("The Guardian", "Wars", "https://www.theguardian.com/world/ukraine/rss"),

    # ---- Middle East ----
    ("The Guardian", "Middle East", "https://www.theguardian.com/world/middleeast/rss"),
    ("BBC News", "Middle East", "https://feeds.bbci.co.uk/news/world/middle_east/rss.xml"),
    ("Times of Israel", "Middle East", "https://www.timesofisrael.com/feed/"),
    ("Al-Monitor", "Middle East", "https://www.al-monitor.com/rss"),
    ("The Washington Post", "Middle East", "https://feeds.washingtonpost.com/rss/world/middle-east"),

    # ---- UK ----
    ("BBC News", "UK", "https://feeds.bbci.co.uk/news/uk/rss.xml"),
    ("The Guardian", "UK", "https://www.theguardian.com/uk-news/rss"),
    ("Sky News", "UK", "https://feeds.skynews.com/feeds/rss/uk.xml"),

    # ---- Europe ----
    ("BBC News", "Europe", "https://feeds.bbci.co.uk/news/world/europe/rss.xml"),
    ("The Guardian", "Europe", "https://www.theguardian.com/world/europe-news/rss"),
    ("France 24", "Europe", "https://www.france24.com/en/europe/rss"),

    # ---- Cyprus: English language ----
    ("Cyprus Mail", "Cyprus", "https://cyprus-mail.com/feed/"),
    ("Cyprus Mail", "Cyprus", "https://cyprus-mail.com/category/cyprus/feed/"),
    ("In-Cyprus", "Cyprus", "https://in-cyprus.philenews.com/feed/"),

    # ---- Cyprus: GREEK language (translated into English by translate_news.py) ----
    ("Typos (Cyprus)", "Cyprus", "https://www.typos.com.cy/feed"),
    # (the next three addresses are GUESSES: the terminal will tell us if they work)
    ("Philenews (Cyprus)", "Cyprus", "https://www.philenews.com/feed/"),

    # ---- Greece: English language ----
    ("Greek Reporter", "Greece", "https://greekreporter.com/feed/"),
    ("Greek City Times", "Greece", "https://greekcitytimes.com/feed/"),

    # ---- Greece: GREEK language (translated into English by translate_news.py) ----
    ("ERT News (Greek)", "Greece", "https://www.ertnews.gr/feed/"),
    ("in.gr", "Greece", "https://www.in.gr/feed"),
    ("enikos.gr", "Greece", "https://www.enikos.gr/feed"),
    ("Dimokratia", "Greece", "https://www.dimokratia.gr/feed"),
    ("Vradini", "Greece", "https://www.vradini.gr/feed"),
    ("Avgi", "Greece", "https://www.avgi.gr/rss.xml"),
    # (the next three addresses are GUESSES: the terminal will tell us if they work)
    ("iefimerida", "Greece", "https://www.iefimerida.gr/rss.xml"),
    ("Naftemporiki", "Greece", "https://www.naftemporiki.gr/feed/"),
   
    # ---- America ----
    ("BBC News", "America", "https://feeds.bbci.co.uk/news/world/us_and_canada/rss.xml"),
    ("BBC News", "America", "https://feeds.bbci.co.uk/news/world/latin_america/rss.xml"),
    ("NPR", "America", "https://feeds.npr.org/1003/rss.xml"),
    ("The Guardian", "America", "https://www.theguardian.com/us-news/rss"),
    ("France 24", "America", "https://www.france24.com/en/americas/rss"),

    # ---- Asia ----
    ("BBC News", "Asia", "https://feeds.bbci.co.uk/news/world/asia/rss.xml"),
    ("France 24", "Asia", "https://www.france24.com/en/asia-pacific/rss"),
    ("The Japan Times", "Asia", "https://www.japantimes.co.jp/feed/"),
    ("The Straits Times", "Asia", "https://www.straitstimes.com/news/asia/rss.xml"),

    # ---- Africa ----
    ("BBC News", "Africa", "https://feeds.bbci.co.uk/news/world/africa/rss.xml"),
    ("France 24", "Africa", "https://www.france24.com/en/africa/rss"),
    ("The Guardian", "Africa", "https://www.theguardian.com/world/africa/rss"),

    # ---- Science ----
    ("BBC News", "Science", "https://feeds.bbci.co.uk/news/science_and_environment/rss.xml"),
    ("The Guardian", "Science", "https://www.theguardian.com/science/rss"),
    ("NPR", "Science", "https://feeds.npr.org/1007/rss.xml"),
    ("ScienceDaily", "Science", "https://www.sciencedaily.com/rss/all.xml"),

    # ---- Other languages: the home press of big European countries ----
    ("Tagesschau (German)", "Global Politics", "https://www.tagesschau.de/index~rss2.xml"),
    ("Der Spiegel (German)", "Global Politics", "https://www.spiegel.de/schlagzeilen/index.rss"),
    ("Le Monde (French)", "Global Politics", "https://www.lemonde.fr/rss/une.xml"),
    ("El País (Spanish)", "Global Politics",
     "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada"),
    ("ANSA (Italian)", "Global Politics", "https://www.ansa.it/sito/ansait_rss.xml"),

    # =====================================================================================
    # NEW OUTLETS. Their addresses are from memory and UNTESTED. Some may fail; that is fine.
    # =====================================================================================

    # ---- More Africa ----
    ("Africanews", "Africa", "https://www.africanews.com/feed/rss"),
    ("Daily Maverick", "Africa", "https://www.dailymaverick.co.za/dmrss/"),
    ("allAfrica", "Africa", "https://allafrica.com/tools/headlines/rdf/latest/headlines.rdf"),
    ("Premium Times (Nigeria)", "Africa", "https://www.premiumtimesng.com/feed"),

    # ---- More Middle East ----
    ("The National (UAE)", "Middle East",
     "https://www.thenationalnews.com/arc/outboundfeeds/rss/?outputType=xml"),
    ("Jerusalem Post", "Middle East", "https://www.jpost.com/rss/rssfeedsfrontpage.aspx"),
    ("Haaretz", "Middle East", "https://www.haaretz.com/srv/haaretz-latest-headlines"),
    ("Middle East Monitor", "Middle East", "https://www.middleeastmonitor.com/feed/"),
    ("Tehran Times", "Middle East", "https://www.tehrantimes.com/rss"),

    # ---- More Wars and Europe ----
    ("Kyiv Independent", "Wars", "https://kyivindependent.com/news-archive/rss/"),
    ("The Moscow Times", "Europe", "https://www.themoscowtimes.com/rss/news"),
    ("Meduza", "Europe", "https://meduza.io/rss/en/all"),
    ("Politico Europe", "Europe", "https://www.politico.eu/feed/"),
    ("Euractiv", "Europe", "https://www.euractiv.com/feed/"),

    # ---- More US and UK outlets (a wider range of viewpoints) ----
    ("The New York Times", "Global Politics",
     "https://rss.nytimes.com/services/xml/rss/nyt/World.xml"),
    ("The Wall Street Journal", "Global Politics", "https://feeds.a.dj.com/rss/RSSWorldNews.xml"),
    ("Fox News", "Global Politics", "https://moxie.foxnews.com/google-publisher/world.xml"),
    ("CBS News", "Global Politics", "https://www.cbsnews.com/latest/rss/world"),
    ("NBC News", "Global Politics", "https://feeds.nbcnews.com/nbcnews/public/world"),
    ("CNN", "Global Politics", "http://rss.cnn.com/rss/edition_world.rss"),
    ("Daily Mail", "Global Politics", "https://www.dailymail.co.uk/news/worldnews/index.rss"),
    ("New York Post", "America", "https://nypost.com/feed/"),
    ("Washington Examiner", "America", "https://www.washingtonexaminer.com/feed"),
    ("The Hill", "America", "https://thehill.com/feed/"),
    ("Daily Wire", "America", "https://www.dailywire.com/feeds/rss.xml"),
]

# The language of each outlet that does NOT write in English.
# (el = Greek, de = German, fr = French, es = Spanish, it = Italian)
LANGUAGES = {
    "Typos (Cyprus)": "el",
    "Philenews (Cyprus)": "el",
    "Sigmalive (Cyprus)": "el",
    "Reporter (Cyprus)": "el",
    "ERT News (Greek)": "el",
    "in.gr": "el",
    "enikos.gr": "el",
    "Dimokratia": "el",
    "Vradini": "el",
    "Avgi": "el",
    "iefimerida": "el",
    "Naftemporiki": "el",
    "Proto Thema": "el",
    "Tagesschau (German)": "de",
    "Der Spiegel (German)": "de",
    "Le Monde (French)": "fr",
    "El País (Spanish)": "es",
    "ANSA (Italian)": "it",
}

# Outlets that report mostly about one tab. A story covered ONLY by outlets of the same
# home tab gets a small head start for that tab (and ranks lower overall).
HOME_TAB = {
    "Cyprus Mail": "Cyprus",
    "In-Cyprus": "Cyprus",
    "Typos (Cyprus)": "Cyprus",
    "Philenews (Cyprus)": "Cyprus",
    "Sigmalive (Cyprus)": "Cyprus",
    "Reporter (Cyprus)": "Cyprus",
    "Greek Reporter": "Greece",
    "Greek City Times": "Greece",
    "ERT News (Greek)": "Greece",
    "in.gr": "Greece",
    "enikos.gr": "Greece",
    "Dimokratia": "Greece",
    "Vradini": "Greece",
    "Avgi": "Greece",
    "iefimerida": "Greece",
    "Naftemporiki": "Greece",
    "Proto Thema": "Greece",
}

# In these tabs, an outlet writing in the given language leads the story
# (its original headline is shown), with the English outlets after it.
PREFERRED_LANGUAGE_BY_TAB = {
    "Cyprus": "el",
    "Greece": "el",
}