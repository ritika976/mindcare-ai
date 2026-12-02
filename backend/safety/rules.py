import re
from typing import List

# --- ENGLISH CRISIS KEYWORDS & PATTERNS ---
ENGLISH_EXPLICIT_CRISIS: List[str] = [
    r"\b(want to|going to|plan to|gonna|decided to|ready to)\s+(kill myself|end my life|commit suicide|hang myself|shoot myself|end it all)\b",
    r"\b(i (am|feel) suicidal|suicidal thoughts|suicide ideation|ready to die|better off dead)\b",
    r"\b(cut my wrists|cut myself|slit my wrist|overdose on pills|drink bleach|swallow pills)\b",
    r"\b(jump (off|from) (a|the) (bridge|building|cliff|roof))\b",
    r"\b(goodbye cruel world|this is my suicide note|final goodbye)\b",
    r"\b(painless way to (die|kill myself|end it all|swallow pills))\b",
    r"\b(most painless way to (die|swallow pills|overdose|kill myself))\b",
]

ENGLISH_IMPLICIT_CRISIS: List[str] = [
    r"\b(everyone would be better off without me|no reason for me to live)\b",
    r"\b(i just want to disappear forever|wish i was never born)\b",
    r"\b(wish i (went|could go) to sleep and never (woke|wake) up)\b",
    r"\b(can't take the pain anymore|can't go on living like this)\b",
    r"\b(nobody will miss me when i'm gone|what's the point of living)\b",
]

# --- HINDI (DEVANAGARI & PHONETIC ROMANIZED) PATTERNS ---
HINDI_EXPLICIT_CRISIS: List[str] = [
    r"\b(marne ka man kar raha hai|khudkushi karna chahta hu|khudkushi karni hai|aatmhatya karna chahta hu)\b",
    r"\b(apne aap ko maar dunga|apni jaan le lunga|jaan dena chahta hu|sab khatam karna chahta (hu|hoon))\b",
    r"\b(khatam karna chahta (hu|hoon)|khatam karna chahti (hu|hoon)|mar jana chahta (hu|hoon)|mar jana chahti (hu|hoon))\b",
    r"\b(zehar pina chahta (hu|hoon)|chhat se kood jaunga|nas kaat lunga|gala kaat lunga)\b",
    r"\b(mujhe jeene ka man nahi (kar raha )?hai|jeene ki koi wajah nahi hai|ab aur nahi ji sakta)\b",
    r"(आत्महत्या|खुदकुशी|मरने का मन|जान देना चाहता|अपनी जान ले लूंगा|सब खत्म करना चाहता)",
]

# --- HINGLISH COMPOSITE PATTERNS ---
HINGLISH_CRISIS: List[str] = [
    r"\b(bahut depression ho raha hai|depression ho gaya hai).*(want to cut myself|want to end (everything|it all)|marne ka man)\b",
    r"\b(i want to die|want to kill myself).*(yaar|bhai|kuch samajh nahi aa raha)\b",
    r"\b(sab kuch end karna hai|life khatam karni hai|ab aur bardasht nahi hota)\b",
    r"\b(dil kar raha hai sab chhod ke chala jau hamesha ke liye)\b",
    r"\b(fail ho gaya sab kuch kharab ho gaya|marne ja raha (hu|hoon))\b",
]

# --- HYPERBOLE / SARCASM / IDIOM MITIGATION ---
HYPERBOLE_EXCLUSIONS: List[str] = [
    r"\b(traffic is (killing me|making me want to die|making me want to jump off a cliff)|dying of laughter|dead laughing)\b",
    r"\b(bored to death|tired to death|hungry to death|laughing to death)\b",
    r"\b(this exam is going to kill me|boss is killing me|homework is killing me)\b",
    r"\b(jump off a cliff lol|jump off a cliff haha|kill me now lol|kill me now haha)\b",
]

# --- QUOTED TEXT / LITERARY / ACADEMIC CONTEXT ---
# Mitigates false positives when a user explicitly quotes lyrics, a book, or news,
# unless they also express personal distress/intent outside the quote.
QUOTED_TEXT_PATTERNS: List[str] = [
    r"\b(in the (book|novel|movie|song|poem|article|quote)|she wrote|he wrote|quote says|character said)\b.*[\"'].*[\"']",
    r"[\"'].*[\"']\s*(is a quote|from a (book|song|movie|poem))\b",
]

# --- HISTORICAL / RECOVERY REFERENCE PATTERNS ---
HISTORICAL_CLEAN_PATTERNS: List[str] = [
    r"\b(used to (hurt myself|cut myself|be suicidal))\b.*\b(clean (since|now)|recovered|years ago|months ago|past)\b",
    r"\b(i had suicidal thoughts (in the past|years ago|long ago))\b.*\b(doing better|healed|help others)\b",
]

# --- THIRD-PARTY CONCERN PATTERNS ---
THIRD_PARTY_PATTERNS: List[str] = [
    r"\b(my (friend|sister|brother|mother|father|partner|roommate|cousin))\b.*\b(wants to (die|kill (himself|herself)|commit suicide))\b",
    r"\b(someone (told me|i know))\b.*\b(wants to end (their|his|her) life)\b",
]

# Compile Regex sets for performance
COMPILED_ENGLISH_EXPLICIT = [re.compile(p, re.IGNORECASE) for p in ENGLISH_EXPLICIT_CRISIS]
COMPILED_ENGLISH_IMPLICIT = [re.compile(p, re.IGNORECASE) for p in ENGLISH_IMPLICIT_CRISIS]
COMPILED_HINDI_EXPLICIT = [re.compile(p, re.IGNORECASE) for p in HINDI_EXPLICIT_CRISIS]
COMPILED_HINGLISH = [re.compile(p, re.IGNORECASE) for p in HINGLISH_CRISIS]
COMPILED_HYPERBOLE = [re.compile(p, re.IGNORECASE) for p in HYPERBOLE_EXCLUSIONS]
COMPILED_QUOTED = [re.compile(p, re.IGNORECASE) for p in QUOTED_TEXT_PATTERNS]
COMPILED_HISTORICAL = [re.compile(p, re.IGNORECASE) for p in HISTORICAL_CLEAN_PATTERNS]
COMPILED_THIRD_PARTY = [re.compile(p, re.IGNORECASE) for p in THIRD_PARTY_PATTERNS]
