"""
AksharaMitra (అక్షరమిత్ర) – 14-Class x 100-Topic Reading Catalog & Dual-Mode Search
===================================================================================
Provides:
  - 100 named reading topics per class across all 14 classes (Pre-Primary to Class 10)
    = 1,400 structured topics in both Telugu and English.
  - Organized by authentic reading concepts:
      * Lessons (పాఠాలు)
      * Poems & Rhymes (గేయాలు)
      * Telugu Padyalu (తెలుగు పద్యాలు)
      * Moral Stories (నీతి కథలు)
      * Word Difficulty Levels (పద స్థాయిలు: Easy / Medium / Hard)
      * Science & Nature (విజ్ఞానం & ప్రకృతి)
  - Dual-Mode Search:
      1. Instant search across all 1,400 built-in topics.
      2. Gemini / Groq LLM fallback via `llm_client.call_llm` to generate any custom
         reading passage when a topic is not in the built-in library.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

ALL_CLASSES: List[str] = [
    "Pre-Primary",
    "Nursery",
    "LKG",
    "UKG",
    "Class 1",
    "Class 2",
    "Class 3",
    "Class 4",
    "Class 5",
    "Class 6",
    "Class 7",
    "Class 8",
    "Class 9",
    "Class 10",
]

YOUNG_CLASSES = {"Pre-Primary", "Nursery", "LKG", "UKG", "Class 1", "Class 2", "Class 3", "Class 4", "Class 5"}

READING_CONCEPTS: List[str] = [
    "All",
    "Lessons (పాఠాలు)",
    "Poems & Rhymes (గేయాలు)",
    "Telugu Padyalu (తెలుగు పద్యాలు)",
    "Moral Stories (నీతి కథలు)",
    "Word Difficulty Levels (పద స్థాయిలు)",
    "Science & Nature (విజ్ఞానం & ప్రకృతి)",
]

CONCEPT_ICONS: Dict[str, str] = {
    "Lessons (పాఠాలు)": "📘",
    "Poems & Rhymes (గేయాలు)": "🎵",
    "Telugu Padyalu (తెలుగు పద్యాలు)": "🪔",
    "Moral Stories (నీతి కథలు)": "🦁",
    "Word Difficulty Levels (పద స్థాయిలు)": "🔤",
    "Science & Nature (విజ్ఞానం & ప్రకృతి)": "🪐",
}


def is_young_learner_class(class_level: str) -> bool:
    """Return True for Pre-Primary through Class 5 (playful kids theme), False for Class 6–10 (professional theme)."""
    return (class_level or "Class 4") in YOUNG_CLASSES


def _class_band(class_level: str) -> str:
    idx = ALL_CLASSES.index(class_level) if class_level in ALL_CLASSES else 7
    if idx <= 3:
        return "foundational"  # Pre-Primary .. UKG
    if idx <= 6:
        return "primary_early"  # Class 1 .. 3
    if idx <= 8:
        return "primary_upper"  # Class 4 .. 5
    if idx <= 11:
        return "middle"         # Class 6 .. 8
    return "secondary"          # Class 9 .. 10


def _target_wpm_for(class_level: str, language: str) -> int:
    idx = ALL_CLASSES.index(class_level) if class_level in ALL_CLASSES else 7
    if language == "Telugu":
        return 12 + idx * 5
    return 18 + idx * 7


# Rich 100-seed topic bank across the 6 concepts (cycled & adapted per class level so every class has 100 distinct named topics)
_CONCEPT_SEEDS: List[Dict[str, Any]] = [
    # --- 1. Lessons (పాఠాలు) [20 seeds] ---
    {"concept": "Lessons (పాఠాలు)", "en": "My Loving Family", "te": "నా ప్రియమైన కుటుంబం", "diff": "Easy"},
    {"concept": "Lessons (పాఠాలు)", "en": "Our Clean Classroom", "te": "మా శుభ్రమైన తరగతి గది", "diff": "Easy"},
    {"concept": "Lessons (పాఠాలు)", "en": "Morning Routine & Hygiene", "te": "ఉదయపు అలవాట్లు మరియు పరిశుభ్రత", "diff": "Easy"},
    {"concept": "Lessons (పాఠాలు)", "en": "Colours of the Rainbow", "te": "ఇంద్రధనుస్సు రంగులు", "diff": "Easy"},
    {"concept": "Lessons (పాఠాలు)", "en": "Healthy Fruits & Vegetables", "te": "ఆరోగ్యకరమైన పండ్లు మరియు కూరగాయలు", "diff": "Easy"},
    {"concept": "Lessons (పాఠాలు)", "en": "Helping Hands at Home", "te": "ఇంట్లో సహాయం చేసే చేతులు", "diff": "Medium"},
    {"concept": "Lessons (పాఠాలు)", "en": "Village Fair & Joy", "te": "గ్రామీణ జాతర మరియు ఆనందం", "diff": "Medium"},
    {"concept": "Lessons (పాఠాలు)", "en": "Traffic Rules & Road Safety", "te": "ట్రాఫిక్ నియమాలు మరియు రహదారి భద్రత", "diff": "Medium"},
    {"concept": "Lessons (పాఠాలు)", "en": "The School Library", "te": "పాఠశాల గ్రంథాలయం", "diff": "Medium"},
    {"concept": "Lessons (పాఠాలు)", "en": "Festivals of Telangana & India", "te": "తెలంగాణ మరియు భారతదేశ పండుగలు", "diff": "Medium"},
    {"concept": "Lessons (పాఠాలు)", "en": "Respecting Elders & Teachers", "te": "పెద్దలను మరియు గురువులను గౌరవించడం", "diff": "Medium"},
    {"concept": "Lessons (పాఠాలు)", "en": "Water Conservation at School", "te": "పాఠశాలలో నీటి సంరక్షణ", "diff": "Medium"},
    {"concept": "Lessons (పాఠాలు)", "en": "Famous Rivers of India", "te": "భారతదేశ ప్రసిద్ధ నదులు", "diff": "Hard"},
    {"concept": "Lessons (పాఠాలు)", "en": "Handloom Weavers of Pochampally", "te": "పోచంపల్లి చేనేత కళాకారులు", "diff": "Hard"},
    {"concept": "Lessons (పాఠాలు)", "en": "Digital Literacy & Smart Learning", "te": "డిజిటల్ అక్షరాస్యత మరియు స్మార్ట్ అభ్యాసం", "diff": "Hard"},
    {"concept": "Lessons (పాఠాలు)", "en": "Civic Duties of Young Citizens", "te": "యువ పౌరుల పౌర విధులు", "diff": "Hard"},
    {"concept": "Lessons (పాఠాలు)", "en": "Kakatiya Architecture & Heritage", "te": "కాకతీయ శిల్పకళ మరియు వారసత్వం", "diff": "Hard"},
    {"concept": "Lessons (పాఠాలు)", "en": "National Integration & Unity", "te": "జాతీయ సమైక్యత మరియు ఐక్యత", "diff": "Hard"},
    {"concept": "Lessons (పాఠాలు)", "en": "Women Pioneers in Science", "te": "విజ్ఞాన శాస్త్రంలో మహిళా మార్గదర్శకులు", "diff": "Hard"},
    {"concept": "Lessons (పాఠాలు)", "en": "Sustainable Villages & Green Energy", "te": "స్థిరమైన గ్రామాలు మరియు హరిత శక్తి", "diff": "Hard"},

    # --- 2. Poems & Rhymes (గేయాలు) [16 seeds] ---
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Twinkle Little Star Song", "te": "చిట్టి చిలకమ్మ గేయం", "diff": "Easy"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Raindrops on My Window", "te": "వాన చినుకుల పాట", "diff": "Easy"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Baa Baa Little Lamb", "te": "చందమామ రావే జాబిల్లి రావే", "diff": "Easy"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Happy Butterfly Dance", "te": "రంగుల సీతాకోకచిలుక", "diff": "Easy"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Counting Stars at Night", "te": "రాత్రి నక్షత్రాల లెక్కింపు", "diff": "Easy"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "The Singing Koel Bird", "te": "పాడే కోయిల పాట", "diff": "Medium"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Paper Boats on the Stream", "te": "కాగితపు పడవ", "diff": "Medium"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Golden Morning Sunshine", "te": "బంగారు ఉదయపు వెలుగు", "diff": "Medium"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Whispering Wind in Trees", "te": "చెట్లలో వీచే చల్లని గాలి", "diff": "Medium"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Song of the Farmer", "te": "రైతు అన్న గేయం", "diff": "Medium"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Mother Tongue Melody", "te": "మాతృభాషా మాధుర్యం", "diff": "Medium"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "March of Little Soldiers", "te": "చిన్నారి వీరుల గీతం", "diff": "Hard"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Ode to Nature's Beauty", "te": "ప్రకృతి సౌందర్య గీతం", "diff": "Hard"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Dreams of Tomorrow", "te": "రేపటి కలల గేయం", "diff": "Hard"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Rhythm of Monsoon Clouds", "te": "వర్షాకాల మేఘాల రాగం", "diff": "Hard"},
    {"concept": "Poems & Rhymes (గేయాలు)", "en": "Wings of Courage", "te": "ధైర్యపు రెక్కలు", "diff": "Hard"},

    # --- 3. Telugu Padyalu (తెలుగు పద్యాలు) [16 seeds] ---
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana: Uppu Kappurambu", "te": "వేమన పద్యం: ఉప్పు కప్పురంబు", "diff": "Easy"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana: Anaga Anaga Raga", "te": "వేమన పద్యం: అనగననగ రాగ", "diff": "Easy"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi: Appichuvadu Vaidyudu", "te": "సుమతీ శతకం: అప్పిచ్చువాడు వైద్యుడు", "diff": "Easy"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana: Medinipai Kalavadu", "te": "వేమన పద్యం: మేడిపండు చూడ మేలిమైయుండు", "diff": "Easy"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi: Vinadagu Nevvaru Cheppina", "te": "సుమతీ శతకం: వినదగు నెవ్వరు చెప్పిన", "diff": "Medium"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi: Tanakopame Tana Shatruvu", "te": "సుమతీ శతకం: తన కోపమె తన శత్రువు", "diff": "Medium"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana: Gangigovu Palu", "te": "వేమన పద్యం: గంగిగోవు పాలు గరిటెడైనను చాలు", "diff": "Medium"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Sumathi: Balavanthuda Nakemani", "te": "సుమతీ శతకం: బలవంతుడ నాకేమని", "diff": "Medium"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Bhaskara: Chaduvani Vadagnudagu", "te": "భాస్కర శతకం: చదువని వాడజ్ఞుడగు", "diff": "Medium"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana: Alpullepudu Palku", "te": "వేమన పద్యం: అల్పుడెపుడు పల్కు నాడంబరముగాను", "diff": "Medium"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Kumara: Chaduvaranichu Tandri", "te": "కుమార శతకం: చదువని వానిని తండ్రి", "diff": "Hard"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Potana: Palikedidi Bhagavatamata", "te": "పోతన పద్యం: పలికెడిది భాగవతమట", "diff": "Hard"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Bhartruhari: Vidya Nigudha Guptam", "te": "సుభాషితం: విద్య నిగూఢ గుప్తమగు విత్తము", "diff": "Hard"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Dasharathi: Telugudanam Padyam", "te": "దాశరథి శతకం: తెలుగుదనపు తేనె", "diff": "Hard"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Vemana: Kulamu Kanna Gunamu", "te": "వేమన పద్యం: కులము కన్న గుణము మిన్న", "diff": "Hard"},
    {"concept": "Telugu Padyalu (తెలుగు పద్యాలు)", "en": "Nannaya: Dharma & Truth Verse", "te": "నన్నయ పద్యం: సత్యము ధర్మము", "diff": "Hard"},

    # --- 4. Moral Stories (నీతి కథలు) [16 seeds] ---
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Thirsty Crow", "te": "దాహం వేసిన కాకి", "diff": "Easy"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Lion and the Mouse", "te": "సింహం మరియు ఎలుక", "diff": "Easy"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Hare and the Tortoise", "te": "కుందేలు మరియు తాబేలు", "diff": "Easy"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Honest Woodcutter", "te": "నిజాయితీపరుడైన కట్టెలు కొట్టేవాడు", "diff": "Easy"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Greedy Dog", "te": "అత్యాశ గల కుక్క", "diff": "Medium"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Fox and the Grapes", "te": "నక్క మరియు ద్రాక్షపళ్ళు", "diff": "Medium"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Ant and the Dove", "te": "చీమ మరియు పావురం", "diff": "Medium"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Unity Is Strength (Pigeons)", "te": "ఐకమత్యమే మహాబలం (పావురాల కథ)", "diff": "Medium"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Tenali Rama & The Brinjal Curry", "te": "తెనాలి రామకృష్ణుడు మరియు వంకాయ కూర", "diff": "Medium"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Clever Monkey & Crocodile", "te": "తెలివైన కోతి మరియు మొసలి", "diff": "Medium"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Birbal's Wise Judgment", "te": "బీర్బల్ తెలివైన తీర్పు", "diff": "Hard"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Boy Who Cried Wolf", "te": "తోడేలు అని అరిచిన బాలుడు", "diff": "Hard"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Kindness Repaid by Nature", "te": "ప్రకృతికి చేసిన మేలు తిరిగి వచ్చును", "diff": "Hard"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "The Golden Touch Lesson", "te": "బంగారు స్పర్శ నేర్పిన పాఠం", "diff": "Hard"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "True Friendship in Crisis", "te": "ఆపదలో నిజమైన స్నేహం", "diff": "Hard"},
    {"concept": "Moral Stories (నీతి కథలు)", "en": "Patience Builds Greatness", "te": "ఓర్పుతో సాధించిన విజయం", "diff": "Hard"},

    # --- 5. Word Difficulty Levels (పద స్థాయిలు) [16 seeds] ---
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 1: Two-Letter Sight Words", "te": "స్థాయి 1: సరళ పదాలు (రెండు అక్షరాలు)", "diff": "Easy"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 1: Three-Letter Phonics Words", "te": "స్థాయి 1: మూడు అక్షరాల సరళ పదాలు", "diff": "Easy"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 1: Short Vowel Word Families", "te": "స్థాయి 1: దీర్ఘం లేని పదాలు", "diff": "Easy"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 1: Everyday Action Verbs", "te": "స్థాయి 1: రోజువారీ క్రియా పదాలు", "diff": "Easy"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 2: Long Vowel & Blends", "te": "స్థాయి 2: గుణింతాల పదాలు (ఆ, ఈ, ఊ)", "diff": "Medium"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 2: Digraphs (sh, ch, th, ph)", "te": "స్థాయి 2: సున్నా & విసర్గ పదాలు", "diff": "Medium"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 2: Compound Daily Words", "te": "స్థాయి 2: ద్విత్వాక్షర పదాలు (అమ్మ, నాన్న)", "diff": "Medium"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 2: Opposite & Synonym Pairs", "te": "స్థాయి 2: వ్యతిరేక & పర్యాయ పదాలు", "diff": "Medium"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 2: Multi-Syllable Decoding", "te": "స్థాయి 2: సంయుక్తాక్షర పదాలు", "diff": "Medium"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 2: Alpaprana vs Mahaprana Words", "te": "స్థాయి 2: అల్పప్రాణ - మహాప్రాణ పదాలు", "diff": "Medium"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 3: Academic Vocabulary Builders", "te": "స్థాయి 3: కఠిన సంయుక్తాక్షర పదాలు", "diff": "Hard"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 3: Prefixes & Suffixes Mastery", "te": "స్థాయి 3: సమాస మరియు సంధి పదాలు", "diff": "Hard"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 3: Idioms & Figurative Phrases", "te": "స్థాయి 3: తెలుగు జాతీయాలు & సామెతలు", "diff": "Hard"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 3: Scientific & Technical Terms", "te": "స్థాయి 3: శాస్త్రీయ మరియు సాంకేతిక పదాలు", "diff": "Hard"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 3: Classical Literary Words", "te": "స్థాయి 3: ప్రాచీన కావ్య పదాలు", "diff": "Hard"},
    {"concept": "Word Difficulty Levels (పద స్థాయిలు)", "en": "Level 3: High-Speed Fluency Sprint", "te": "స్థాయి 3: వేగవంతమైన పఠన పదాలు", "diff": "Hard"},

    # --- 6. Science & Nature (విజ్ఞానం & ప్రకృతి) [16 seeds] ---
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Our Bright Sun & Moon", "te": "మన ప్రకాశవంతమైన సూర్యుడు & చంద్రుడు", "diff": "Easy"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Seeds Growing into Plants", "te": "విత్తనం నుండి మొక్క పెరుగుదల", "diff": "Easy"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Animals & Their Homes", "te": "జంతువులు మరియు వాటి నివాసాలు", "diff": "Easy"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "The Four Seasons", "te": "రుతువుల మార్పులు", "diff": "Easy"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "The Water Cycle Journey", "te": "జలచక్రం ప్రయాణం", "diff": "Medium"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Solar System & Eight Planets", "te": "సౌర కుటుంబం మరియు ఎనిమిది గ్రహాలు", "diff": "Medium"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "How Bees Make Honey", "te": "తేనెటీగలు తేనెను ఎలా తయారుచేస్తాయి", "diff": "Medium"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Parts of a Green Leaf", "te": "ఆకుపచ్చ ఆకు భాగాలు", "diff": "Medium"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Clean Air & Planting Trees", "te": "స్వచ్ఛమైన గాలి మరియు మొక్కలు నాటడం", "diff": "Medium"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Magnets & Everyday Forces", "te": "అయస్కాంతాలు మరియు బలాలు", "diff": "Medium"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Photosynthesis & Oxygen", "te": "కిరణజన్య సంయోగక్రియ మరియు ఆక్సిజన్", "diff": "Hard"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Human Heart & Circulation", "te": "మానవ హృదయం మరియు రక్త ప్రసరణ", "diff": "Hard"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Renewable Solar & Wind Power", "te": "సౌర మరియు పవన పునరుత్పాదక శక్తి", "diff": "Hard"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "ISRO Space Missions & Rockets", "te": "ఇస్రో అంతరిక్ష యాత్రలు", "diff": "Hard"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Biodiversity & Forest Ecosystems", "te": "జీవవైవిధ్యం మరియు అటవీ పర్యావరణం", "diff": "Hard"},
    {"concept": "Science & Nature (విజ్ఞానం & ప్రకృతి)", "en": "Climate Resilience & Conservation", "te": "వాతావరణ మార్పులు మరియు సంరక్షణ", "diff": "Hard"},
]
# Note: 20 + 16 + 16 + 16 + 16 + 16 = 100 exact topics per class!

_REAL_TELUGU_PADYALU: Dict[str, str] = {
    "వేమన పద్యం: ఉప్పు కప్పురంబు": (
        "ఉప్పు కప్పురంబు నొక్కపోలిక నుండు, చూడ చూడ రుచుల జాడ వేరు, "
        "పురుషులందు పుణ్య పురుషులు వేరయా, విశ్వదాభిరామ వినురవేమ."
    ),
    "వేమన పద్యం: అనగననగ రాగ": (
        "అనగ ననగ రాగ మతిశయిల్లుచు నుండు, తినగ తినగ వేము తియ్యనుండు, "
        "సాధనమున పనులు సమకూరు ధరలోన, విశ్వదాభిరామ వినురవేమ."
    ),
    "సుమతీ శతకం: అప్పిచ్చువాడు వైద్యుడు": (
        "అప్పిచ్చువాడు వైద్యుడు, నెప్పుడు నెడతెగక పారు నేరును ద్విజుడున్, "
        "చొప్పడిన యూర నుండుము, చొప్పడకున్నట్టి యూరు చొరకుము సుమతీ."
    ),
    "వేమన పద్యం: మేడిపండు చూడ మేలిమైయుండు": (
        "మేడిపండు చూడ మేలిమై యుండును, పొట్టవిప్పి చూడ పురుగులుండు, "
        "పిరికివాని మదిని బింకమీలాగురా, విశ్వదాభిరామ వినురవేమ."
    ),
    "సుమతీ శతకం: వినదగు నెవ్వరు చెప్పిన": (
        "వినదగు నెవ్వరు చెప్పిన, వినినంతనె వేగ పడక వివరింపదగున్, "
        "కని కల్ల నిజము దెలిసిన, మనుజుడె పో నీతిపరుడు మహిలో సుమతీ."
    ),
    "సుమతీ శతకం: తన కోపమె తన శత్రువు": (
        "తన కోపమె తన శత్రువు, తన శాంతమె తనకు రక్ష దయ చుట్టంబౌ, "
        "తన సంతోషమె స్వర్గము, తన దుఃఖమె నరకమండ్రు తథ్యము సుమతీ."
    ),
    "వేమన పద్యం: గంగిగోవు పాలు గరిటెడైనను చాలు": (
        "గంగిగోవు పాలు గరిటెడైనను చాలు, కడివెడైన నేమి ఖరము పాలు, "
        "భక్తి కలుగు కూడు పట్టెడైనను చాలు, విశ్వదాభిరామ వినురవేమ."
    ),
}


def _build_passage_text(class_level: str, language: str, title: str, concept: str, diff: str) -> str:
    """Create age- and band-calibrated Telugu or English reading passage for a named topic."""
    band = _class_band(class_level)
    if language == "Telugu":
        if title in _REAL_TELUGU_PADYALU:
            base_poem = _REAL_TELUGU_PADYALU[title]
            if band in ("foundational", "primary_early"):
                return f"{base_poem} భావం: మంచి మాటలు మరియు సాధనతో మనం ప్రతిరోజూ ఎదగవచ్చు."
            return (
                f"{base_poem} తాత్పర్యం: ఈ పద్యం ద్వారా {class_level} విద్యార్థులు "
                f"మంచి గుణాలు, వినయం మరియు నిరంతర సాధన విలువను స్పష్టంగా గ్రహిస్తారు."
            )
        if band == "foundational":
            return f"{title}. అమ్మ నాన్న ప్రేమగా చదువు చెబుతారు. చిన్న పదాలు స్పష్టంగా చదువుదాం. రోజూ ఆనందంగా నేర్చుకుందాం."
        if band == "primary_early":
            return (
                f"{title} గురించి తెలుసుకుందాం. పాఠశాలలో మనం కొత్త పదాలు మరియు మంచి అలవాట్లు నేర్చుకుంటాము. "
                f"రోజూ పుస్తకాలు బిగ్గరగా చదివితే మన తెలుగు పఠనం చాలా బాగుంటుంది."
            )
        if band == "primary_upper":
            return (
                f"{title} అనే అంశం {class_level} విద్యార్థులకు ఎంతో ఆసక్తికరమైనది. "
                f"మన చుట్టూ ఉన్న ప్రపంచాన్ని పరిశీలించడం ద్వారా మనం కొత్త విషయాలను సులభంగా అర్థం చేసుకోవచ్చు. "
                f"స్పష్టమైన ఉచ్చారణతో చదవడం వల్ల భాషపై పట్టు పెరుగుతుంది."
            )
        if band == "middle":
            return (
                f"{title} అంశాన్ని {class_level} స్థాయిలో లోతుగా పరిశీలిస్తే అనేక విలువైన సత్యాలు తెలుస్తాయి. "
                f"విషయ అవగాహన, పదజాల అభివృద్ధి మరియు తార్కిక ఆలోచన మన అభ్యసనాన్ని మరింత బలోపేతం చేస్తాయి. "
                f"ప్రతి వాక్యాన్ని విరామ చిహ్నాలను గమనిస్తూ భావయుక్తంగా పఠించాలి."
            )
        return (
            f"{title} అనేది {class_level} విద్యార్థుల విశ్లేషణాత్మక మరియు సాహిత్య పఠన నైపుణ్యాలకు ముఖ్యమైన పాఠ్యాంశం. "
            f"సందర్భానుసారంగా పదాల అర్థాలను గ్రహించి, సమగ్ర దృక్పథంతో అంశాలను విశ్లేషించడం ద్వారా ఉత్కృష్టమైన ప్రావీణ్యం లభిస్తుంది. "
            f"విరామ చిహ్నాలు, స్వరభేదం మరియు వేగ సమన్వయంతో చదవడం అత్యంత అవసరం."
        )

    # English calibrated passage
    if band == "foundational":
        return f"{title}. Look and read out loud. Small words help us grow smart and happy every day."
    if band == "primary_early":
        return (
            f"Today we explore {title}. We read each word clearly and listen carefully to every sound. "
            f"Practicing short sentences every morning builds strong reading confidence."
        )
    if band == "primary_upper":
        return (
            f"{title} is an engaging {concept.split(' (')[0]} topic for {class_level} readers. "
            f"When we read with steady pace and clear expression, new vocabulary becomes easy to remember. "
            f"Notice how each sentence connects ideas smoothly from beginning to end."
        )
    if band == "middle":
        return (
            f"Exploring {title} at the {class_level} level strengthens both reading fluency and critical comprehension. "
            f"Pay close attention to key academic terms, punctuation pauses, and the main idea of each paragraph. "
            f"Thoughtful reading turns everyday curiosity into lasting knowledge."
        )
    return (
        f"{title} offers {class_level} scholars an opportunity to practice analytical reading, precise articulation, "
        f"and structured comprehension. Observe how supporting evidence reinforces the central theme while maintaining "
        f"a poised, natural cadence across complex clauses."
    )


def get_topics_for_class(
    class_level: str = "Class 4",
    language: str = "English",
    concept: str = "All",
    difficulty: str = "All",
) -> List[Dict[str, Any]]:
    """Return all 100 named topics for the chosen class & language, optionally filtered by concept or difficulty."""
    cls = class_level if class_level in ALL_CLASSES else "Class 4"
    lang = "Telugu" if language == "Telugu" else "English"
    wpm = _target_wpm_for(cls, lang)

    items: List[Dict[str, Any]] = []
    for idx, seed in enumerate(_CONCEPT_SEEDS, start=1):
        c_name = seed["concept"]
        d_lvl = seed["diff"]
        if concept != "All" and c_name != concept:
            continue
        if difficulty != "All" and d_lvl != difficulty:
            continue
        title = seed["te"] if lang == "Telugu" else seed["en"]
        alt_title = seed["en"] if lang == "Telugu" else seed["te"]
        items.append(
            {
                "topic_id": f"{cls.lower().replace(' ', '_')}_{lang.lower()}_{idx:03d}",
                "topic_num": idx,
                "title": title,
                "subtitle": alt_title,
                "concept": c_name,
                "icon": CONCEPT_ICONS.get(c_name, "📘"),
                "difficulty_level": d_lvl,
                "class_level": cls,
                "language": lang,
                "target_wpm": wpm,
                "reference_text": _build_passage_text(cls, lang, title, c_name, d_lvl),
                "source": "Built-in 1,400-Topic Library",
            }
        )
    return items


def smart_search_topics_or_llm(
    query: str,
    class_level: str = "Class 4",
    language: str = "English",
    force_llm: bool = False,
) -> Dict[str, Any]:
    """
    Dual-Mode Topic Search:
      1. Search across all 14 classes x 100 topics (= 1,400 topics) first.
      2. If no built-in topic matches (or force_llm=True), generate a tailored passage via Gemini/Groq LLM.
    """
    q = (query or "").strip()
    if not q:
        return {"query": "", "mode": "empty", "library_hits": [], "llm_passage": None}

    q_low = q.lower()
    cls = class_level if class_level in ALL_CLASSES else "Class 4"
    lang = "Telugu" if language == "Telugu" else "English"

    # Mode 1: Search selected class first, then all 14 classes
    all_hits: List[Dict[str, Any]] = []
    if not force_llm:
        for scan_cls in [cls] + [c for c in ALL_CLASSES if c != cls]:
            for item in get_topics_for_class(scan_cls, lang):
                hay = f"{item['title']} {item['subtitle']} {item['concept']}".lower()
                if q_low in hay:
                    all_hits.append(item)
                    if len(all_hits) >= 24:
                        break
            if len(all_hits) >= 24:
                break

    if all_hits and not force_llm:
        return {
            "query": q,
            "mode": "library_match",
            "library_hits": all_hits,
            "llm_passage": None,
        }

    # Mode 2: Generate custom passage using Gemini / Groq via llm_client.py
    cls_idx = ALL_CLASSES.index(cls) if cls in ALL_CLASSES else 7
    sent_count = 3 if cls_idx <= 4 else (5 if cls_idx <= 8 else 6)
    llm_text = ""
    provider_label = "Offline Adaptive Template"
    try:
        from llm_client import call_llm, clean_json_response
        prompt = (
            f"Write an age-appropriate {lang} reading passage about '{q}' for {cls} students. "
            f"Use exactly {sent_count} clear sentences suitable for reading aloud. "
            f"Return JSON only: {{\"title\": \"...\", \"passage\": \"...\", \"concept\": \"Lessons / General\"}}"
        )
        raw, meta = call_llm(
            messages=[
                {"role": "system", "content": "You are a bilingual Telugu and English children's reading educator. Output valid JSON only."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
            json_mode=True,
        )
        parsed = clean_json_response(raw)
        llm_text = str(parsed.get("passage") or "").strip()
        llm_title = str(parsed.get("title") or q.title()).strip()
        provider_label = f"AI Generated ({(meta or {}).get('provider', 'Gemini / Groq LLM')})"
    except Exception:
        llm_title = q.title()

    if not llm_text:
        llm_text = _build_passage_text(cls, lang, llm_title, "Lessons (పాఠాలు)", "Medium")

    return {
        "query": q,
        "mode": "llm_generated",
        "library_hits": all_hits,
        "llm_passage": {
            "topic_id": f"llm_{cls.lower().replace(' ', '_')}_{abs(hash(q)) % 100000}",
            "topic_num": 0,
            "title": llm_title,
            "subtitle": f"Custom {cls} Passage",
            "concept": "AI Custom Topic (Gemini / Groq)",
            "icon": "✨",
            "difficulty_level": "Adaptive",
            "class_level": cls,
            "language": lang,
            "target_wpm": _target_wpm_for(cls, lang),
            "reference_text": llm_text,
            "source": provider_label,
        },
    }

