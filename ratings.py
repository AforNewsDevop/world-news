# ratings.py
# How each outlet leans, according to published rating organisations.
# We never guess: an outlet that is not listed here shows as "Unrated".
#
# The scale (as used by AllSides): Left, Lean Left, Center, Lean Right, Right.
# Ratings describe the outlet's general leaning in its online written news.
# They do NOT describe any single article, and "left" and "right" mean different
# things in different countries (most rating services focus on US and UK media).
#
# To add a rating: write the outlet's name exactly as in sources.py, then its rating.
# Rule used: AllSides' published rating first; if AllSides has none, Media Bias/Fact Check
# (its "Left-Center" = Lean Left, "Least Biased" = Center, "Right-Center" = Lean Right).

RATINGS = {
    # --- rated by AllSides ---
    "BBC News": "Center",
    "The Guardian": "Left",
    "NPR": "Lean Left",
    "The New York Times": "Lean Left",
    "The Washington Post": "Lean Left",
    "The Wall Street Journal": "Center",
    "NBC News": "Lean Left",
    "CNN": "Lean Left",
    "Fox News": "Right",
    "Daily Mail": "Lean Right",
    "New York Post": "Right",
    "Washington Examiner": "Lean Right",
    "The Hill": "Center",
    "Daily Wire": "Right",
    "Al Jazeera": "Lean Left",
    "Deutsche Welle": "Center",
    "Times of Israel": "Center",
    "Haaretz": "Lean Left",
    "Le Monde (French)": "Left",
    "The Moscow Times": "Center",
    # --- AllSides has no rating: taken from Media Bias/Fact Check ---
    "France 24": "Center",
    "Tagesschau (German)": "Center",
    "Der Spiegel (German)": "Lean Left",
    "Kyiv Independent": "Lean Left",
    "Meduza": "Left",
}

# Where each rating comes from (so you can check it), read in December 2026.
RATING_NOTES = {
    "BBC News": "AllSides: Center (medium confidence).",
    "The Guardian": "AllSides: Left. A 2021 blind survey had rated it Lean Left.",
    "NPR": "AllSides (Online News): Lean Left.",
    "The New York Times": "AllSides (News section): Lean Left. Its opinion section is Left.",
    "The Washington Post": "AllSides: Lean Left. Its editorial board is rated Lean Right.",
    "The Wall Street Journal": "AllSides (News section): Center.",
    "NBC News": "AllSides (Digital): Lean Left.",
    "CNN": "AllSides: Lean Left. Its Oct 2026 blind survey read Center; AllSides has not published a change.",
    "Fox News": "AllSides: Right. Its Oct 2026 blind survey read Lean Right; AllSides has not published a change.",
    "Daily Mail": "AllSides: Lean Right.",
    "New York Post": "AllSides (News): Right, moved from Lean Right in June 2026 (medium confidence).",
    "Washington Examiner": "AllSides: Lean Right.",
    "The Hill": "AllSides: Center.",
    "Daily Wire": "AllSides: Right (updated Sept 2026).",
    "Al Jazeera": "AllSides: Lean Left (low confidence).",
    "Deutsche Welle": "AllSides: Center (low confidence). Media Bias/Fact Check: Left-Center.",
    "Times of Israel": "AllSides: Center (low confidence).",
    "Haaretz": "AllSides: Lean Left (independent review, low confidence).",
    "Le Monde (French)": "AllSides: Left (independent review, low confidence). Media Bias/Fact Check: Left-Center.",
    "The Moscow Times": "AllSides: Center (independent review, low confidence). Media Bias/Fact Check: Left-Center.",
    "France 24": "Media Bias/Fact Check: Least Biased. AllSides: not rated.",
    "Tagesschau (German)": "Media Bias/Fact Check: Least Biased.",
    "Der Spiegel (German)": "Media Bias/Fact Check: Left-Center.",
    "Kyiv Independent": "Media Bias/Fact Check: Left-Center.",
    "Meduza": "Media Bias/Fact Check: Left. Careful: this reflects its opposition to the Russian state, which is not the Western left.",
}

# Who pays for the outlet, when that is clearly public knowledge.
FUNDING = {
    "BBC News": "Public broadcaster",
    "NPR": "Public media",
    "ERT News (Greek)": "Public broadcaster",
    "Tagesschau (German)": "Public broadcaster",
    "Deutsche Welle": "State-funded",
    "France 24": "State-funded",
    "Al Jazeera": "State-funded",
    "Tehran Times": "State-run",
}