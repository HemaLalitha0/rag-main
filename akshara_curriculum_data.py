"""
AksharaMitra (అక్షరమిత్ర) – Bilingual Curriculum, Phonics, Music & Games Data
An Education Technology Innovation by SHR Trinity

Provides structured, grade-appropriate Telugu and English data for:
- Module 2: Aksharamala & English A-Z Alphabet Learning
- Module 3: Phonics & Sound Learning (Blending, Segmentation, Minimal Pairs)
- Module 4: Music, Rhymes & Audio Learning (Lyrics + Web Audio Melody Notes)
- Module 5: Interactive Learning Games (Difficulty & Grade-wise)
"""

from typing import Any, Dict, List

# ============================================================================
# MODULE 2: ENGLISH A-Z ALPHABET & TELUGU PRANA PAIRS
# ============================================================================

ENGLISH_ALPHABET: List[Dict[str, Any]] = [
    {"upper": "A", "lower": "a", "is_vowel": True, "sound": "/æ/ as in Apple", "word": "Apple", "emoji": "🍎", "telugu_meaning": "ఆపిల్ పండు", "stroke_hint": "Slant down left, slant down right, bar across"},
    {"upper": "B", "lower": "b", "is_vowel": False, "sound": "/b/ as in Ball", "word": "Ball", "emoji": "⚽", "telugu_meaning": "బంతి", "stroke_hint": "Line down, top bump, bottom bump"},
    {"upper": "C", "lower": "c", "is_vowel": False, "sound": "/k/ as in Cat", "word": "Cat", "emoji": "🐱", "telugu_meaning": "పిల్లి", "stroke_hint": "Curve around left like a crescent moon"},
    {"upper": "D", "lower": "d", "is_vowel": False, "sound": "/d/ as in Dog", "word": "Dog", "emoji": "🐶", "telugu_meaning": "కుక్క", "stroke_hint": "Line down, big curve to the right"},
    {"upper": "E", "lower": "e", "is_vowel": True, "sound": "/ɛ/ as in Elephant", "word": "Elephant", "emoji": "🐘", "telugu_meaning": "ఏనుగు", "stroke_hint": "Line down, three horizontal bars"},
    {"upper": "F", "lower": "f", "is_vowel": False, "sound": "/f/ as in Fish", "word": "Fish", "emoji": "🐟", "telugu_meaning": "చేప", "stroke_hint": "Line down, top bar, middle bar"},
    {"upper": "G", "lower": "g", "is_vowel": False, "sound": "/ɡ/ as in Grapes", "word": "Grapes", "emoji": "🍇", "telugu_meaning": "ద్రాక్ష", "stroke_hint": "Curve like C, then step inward"},
    {"upper": "H", "lower": "h", "is_vowel": False, "sound": "/h/ as in House", "word": "House", "emoji": "🏠", "telugu_meaning": "ఇల్లు", "stroke_hint": "Two lines down, bridge across middle"},
    {"upper": "I", "lower": "i", "is_vowel": True, "sound": "/ɪ/ as in Igloo", "word": "Igloo", "emoji": "🧊", "telugu_meaning": "మంచు ఇల్లు", "stroke_hint": "Line down with top and bottom caps"},
    {"upper": "J", "lower": "j", "is_vowel": False, "sound": "/dʒ/ as in Jug", "word": "Jug", "emoji": "🏺", "telugu_meaning": "కూజా", "stroke_hint": "Line down and hook left at bottom"},
    {"upper": "K", "lower": "k", "is_vowel": False, "sound": "/k/ as in Kite", "word": "Kite", "emoji": "🪁", "telugu_meaning": "గాలిపటం", "stroke_hint": "Line down, kick in, kick out"},
    {"upper": "L", "lower": "l", "is_vowel": False, "sound": "/l/ as in Lion", "word": "Lion", "emoji": "🦁", "telugu_meaning": "సింహం", "stroke_hint": "Line down, foot to the right"},
    {"upper": "M", "lower": "m", "is_vowel": False, "sound": "/m/ as in Mango", "word": "Mango", "emoji": "🥭", "telugu_meaning": "మామిడి పండు", "stroke_hint": "Up, slant down, slant up, down"},
    {"upper": "N", "lower": "n", "is_vowel": False, "sound": "/n/ as in Nest", "word": "Nest", "emoji": "🪺", "telugu_meaning": "పక్షి గూడు", "stroke_hint": "Line up, slant down, line up"},
    {"upper": "O", "lower": "o", "is_vowel": True, "sound": "/ɒ/ as in Orange", "word": "Orange", "emoji": "🍊", "telugu_meaning": "నారింజ", "stroke_hint": "Draw a full smooth circle"},
    {"upper": "P", "lower": "p", "is_vowel": False, "sound": "/p/ as in Peacock", "word": "Peacock", "emoji": "🦚", "telugu_meaning": "నెమలి", "stroke_hint": "Line down, top loop to middle"},
    {"upper": "Q", "lower": "q", "is_vowel": False, "sound": "/kw/ as in Queen", "word": "Queen", "emoji": "👑", "telugu_meaning": "రాణి", "stroke_hint": "Circle like O, add little tail"},
    {"upper": "R", "lower": "r", "is_vowel": False, "sound": "/r/ as in Rabbit", "word": "Rabbit", "emoji": "🐇", "telugu_meaning": "కుందేలు", "stroke_hint": "Line down, top loop, slant leg out"},
    {"upper": "S", "lower": "s", "is_vowel": False, "sound": "/s/ as in Sun", "word": "Sun", "emoji": "☀️", "telugu_meaning": "సూర్యుడు", "stroke_hint": "Curve left then curve right like a snake"},
    {"upper": "T", "lower": "t", "is_vowel": False, "sound": "/t/ as in Tiger", "word": "Tiger", "emoji": "🐯", "telugu_meaning": "పులి", "stroke_hint": "Top bar across, line straight down"},
    {"upper": "U", "lower": "u", "is_vowel": True, "sound": "/ʌ/ as in Umbrella", "word": "Umbrella", "emoji": "☂️", "telugu_meaning": "గొడుగు", "stroke_hint": "Down, curve around bottom, go up"},
    {"upper": "V", "lower": "v", "is_vowel": False, "sound": "/v/ as in Van", "word": "Van", "emoji": "🚐", "telugu_meaning": "వ్యాన్", "stroke_hint": "Slant down to point, slant up"},
    {"upper": "W", "lower": "w", "is_vowel": False, "sound": "/w/ as in Watch", "word": "Watch", "emoji": "⌚", "telugu_meaning": "గడియారం", "stroke_hint": "Down, up, down, up like two Vs"},
    {"upper": "X", "lower": "x", "is_vowel": False, "sound": "/ks/ as in Xylophone", "word": "Xylophone", "emoji": "🎵", "telugu_meaning": "సంగీత వాయిద్యం", "stroke_hint": "Criss-cross two diagonal lines"},
    {"upper": "Y", "lower": "y", "is_vowel": False, "sound": "/j/ as in Yak", "word": "Yak", "emoji": "🐃", "telugu_meaning": "యాక్", "stroke_hint": "Small V on top, stem straight down"},
    {"upper": "Z", "lower": "z", "is_vowel": False, "sound": "/z/ as in Zebra", "word": "Zebra", "emoji": "🦓", "telugu_meaning": "జీబ్రా", "stroke_hint": "Across top, slant down left, across bottom"},
]

TELUGU_PRANA_PAIRS: List[Dict[str, str]] = [
    {"alpa": "క (ka)", "maha": "ఖ (kha)", "tip": "Alpaprana 'క' uses soft breath; Mahaprana 'ఖ' releases a strong puff of air.", "alpa_word": "కమలం (Lotus)", "maha_word": "ఖడ్గం (Sword)"},
    {"alpa": "గ (ga)", "maha": "ఘ (gha)", "tip": "Feel throat vibration for 'గ', add a strong breathy release for 'ఘ'.", "alpa_word": "గంట (Bell)", "maha_word": "ఘటం (Pot)"},
    {"alpa": "చ (cha)", "maha": "ఛ (chha)", "tip": "Keep 'చ' crisp and light; push extra air for 'ఛ'.", "alpa_word": "చంద్రుడు (Moon)", "maha_word": "ఛత్రం (Umbrella)"},
    {"alpa": "జ (ja)", "maha": "ఝ (jha)", "tip": "'జ' is gentle; 'ఝ' has heavy breath aspiration.", "alpa_word": "జడ (Braid)", "maha_word": "ఝషం (Fish)"},
    {"alpa": "ట (ta)", "maha": "ఠ (tha)", "tip": "Curl tongue back gently for 'ట'; add strong breath for 'ఠ'.", "alpa_word": "టమాట (Tomato)", "maha_word": "కంఠం (Throat)"},
    {"alpa": "డ (da)", "maha": "ఢ (dha)", "tip": "Retroflex 'డ' vs aspirated 'ఢ'.", "alpa_word": "డబ్బా (Box)", "maha_word": "ఢంకా (Drum)"},
    {"alpa": "త (tha)", "maha": "థ (thha)", "tip": "Touch upper teeth lightly for 'త'; aspirate strongly for 'థ'.", "alpa_word": "తల (Head)", "maha_word": "రథం (Chariot)"},
    {"alpa": "ద (da)", "maha": "ధ (dha)", "tip": "Dental 'ద' vs aspirated 'ధ'.", "alpa_word": "దండ (Garland)", "maha_word": "ధనుస్సు (Bow)"},
    {"alpa": "ప (pa)", "maha": "ఫ (pha)", "tip": "Put a tissue in front of lips: 'ప' barely moves it, 'ఫ' blows it!", "alpa_word": "పలక (Slate)", "maha_word": "ఫలం (Fruit)"},
    {"alpa": "బ (ba)", "maha": "భ (bha)", "tip": "Soft lips for 'బ', strong breathy release for 'భ'.", "alpa_word": "బంతి (Ball)", "maha_word": "భవనం (Building)"},
]

# ============================================================================
# MODULE 3: PHONICS, BLENDING & SEGMENTATION
# ============================================================================

PHONICS_BLENDING_EXERCISES: Dict[str, List[Dict[str, Any]]] = {
    "English": [
        {"parts": ["c", "a", "t"], "word": "cat", "emoji": "🐱", "level": "Beginner", "tip": "Blend /k/ + /æ/ + /t/ smoothly."},
        {"parts": ["s", "u", "n"], "word": "sun", "emoji": "☀️", "level": "Beginner", "tip": "Blend /s/ + /ʌ/ + /n/."},
        {"parts": ["b", "a", "l", "l"], "word": "ball", "emoji": "⚽", "level": "Beginner", "tip": "Blend /b/ + /ɔː/ + /l/."},
        {"parts": ["sh", "i", "p"], "word": "ship", "emoji": "🚢", "level": "Intermediate", "tip": "Digraph 'sh' makes one /ʃ/ sound + /ɪ/ + /p/."},
        {"parts": ["ch", "a", "i", "r"], "word": "chair", "emoji": "🪑", "level": "Intermediate", "tip": "Digraph 'ch' + 'air' rime."},
        {"parts": ["tr", "e", "e"], "word": "tree", "emoji": "🌳", "level": "Intermediate", "tip": "Blend 'tr' + long vowel 'ee'."},
        {"parts": ["pl", "a", "n", "e", "t"], "word": "planet", "emoji": "🪐", "level": "Advanced", "tip": "Two syllables: plan + et."},
        {"parts": ["g", "a", "r", "d", "e", "n"], "word": "garden", "emoji": "🌻", "level": "Advanced", "tip": "Two syllables: gar + den."},
    ],
    "Telugu": [
        {"parts": ["అ", "మ్", "మ"], "word": "అమ్మ", "emoji": "👩", "level": "Beginner", "tip": "అ + మ్మ (Ma with Ma-ottu)"},
        {"parts": ["ప", "ల", "క"], "word": "పలక", "emoji": "📝", "level": "Beginner", "tip": "ప + ల + క (3 simple aksharas)"},
        {"parts": ["క", "మ", "లం"], "word": "కమలం", "emoji": "🪷", "level": "Beginner", "tip": "క + మ + లం (Sunna adds 'm')"},
        {"parts": ["ఆ", "కా", "శం"], "word": "ఆకాశం", "emoji": "🌌", "level": "Intermediate", "tip": "ఆ + కా (క+ా) + శం"},
        {"parts": ["పు", "స్త", "కం"], "word": "పుస్తకం", "emoji": "📖", "level": "Intermediate", "tip": "పు + స్త (స+్+త) + కం"},
        {"parts": ["పా", "ఠ", "శా", "ల"], "word": "పాఠశాల", "emoji": "🏫", "level": "Intermediate", "tip": "పా + ఠ + శా + ల"},
        {"parts": ["గ్రం", "థా", "ల", "యం"], "word": "గ్రంథాలయం", "emoji": "🏛️", "level": "Advanced", "tip": "గ్రం + థా + ల + యం"},
        {"parts": ["వి", "జ్ఞా", "న", "శా", "స్త్రం"], "word": "విజ్ఞానశాస్త్రం", "emoji": "🔬", "level": "Advanced", "tip": "వి + జ్ఞా + న + శా + స్త్రం"},
    ],
}

PHONEME_LISTENING_QUIZ: List[Dict[str, Any]] = [
    {"language": "English", "prompt_audio": "cat", "question": "Which beginning sound do you hear in 'Cat'?", "options": ["/k/ (C)", "/b/ (B)", "/s/ (S)", "/m/ (M)"], "answer": "/k/ (C)"},
    {"language": "English", "prompt_audio": "ship", "question": "Which digraph sound starts the word 'Ship'?", "options": ["sh", "ch", "th", "ph"], "answer": "sh"},
    {"language": "English", "prompt_audio": "apple", "question": "Which short vowel starts 'Apple'?", "options": ["a", "e", "i", "o"], "answer": "a"},
    {"language": "English", "prompt_audio": "tree", "question": "How many syllables are in 'Tree'?", "options": ["1", "2", "3", "4"], "answer": "1"},
    {"language": "Telugu", "prompt_audio": "ఖడ్గం", "question": "'ఖడ్గం' ఏ అక్షరంతో మొదలవుతుంది? (Which letter starts Khadgam?)", "options": ["ఖ (Mahaprana)", "క (Alpaprana)", "గ", "ఘ"], "answer": "ఖ (Mahaprana)"},
    {"language": "Telugu", "prompt_audio": "ఆవు", "question": "'ఆవు' లో మొదటి అచ్చు ఏది? (First vowel in Aavu?)", "options": ["ఆ (Deergham)", "అ (Hrasvam)", "ఇ", "ఈ"], "answer": "ఆ (Deergham)"},
    {"language": "Telugu", "prompt_audio": "ఫలం", "question": "'ఫలం' లో మహాప్రాణాక్షరం ఏది?", "options": ["ఫ", "ప", "బ", "భ"], "answer": "ఫ"},
    {"language": "Telugu", "prompt_audio": "కమలం", "question": "'కమలం' లో ఎన్ని అక్షరాలు ఉన్నాయి?", "options": ["3 (క-మ-లం)", "2", "4", "5"], "answer": "3 (క-మ-లం)"},
]

# ============================================================================
# MODULE 4: MUSIC, RHYMES & AUDIO LEARNING
# ============================================================================

MUSIC_RHYMES_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "te_akshara_song",
        "title": "తెలుగు అక్షరమాల పాట (Telugu Aksharamala Song)",
        "language": "Telugu",
        "category": "Alphabet Song",
        "age_band": "Classes 1–4",
        "tempo_bpm": 100,
        "melody_hz": [261.63, 293.66, 329.63, 349.23, 392.00, 349.23, 329.63, 293.66],
        "lyrics": [
            {"line": "అ ఆ ఇ ఈ ఉ ఊ ఋ ౠ — అచ్చులు నేర్చుకుందాం రా!", "sub": "A Aa I Ee U Oo Ru Roo — Let's learn the Achulu!"},
            {"line": "ఎ ఏ ఐ ఒ ఓ ఔ అం అః — చక్కగా పాడుకుందాం రా!", "sub": "E Ae Ai O Oh Au Am Aha — Let's sing joyfully!"},
            {"line": "క ఖ గ ఘ ఙ — కమలం విరిసే వేళ!", "sub": "Ka Kha Ga Gha Nga — Time for the lotus to bloom!"},
            {"line": "చ ఛ జ ఝ ఞ — చందమామ రావే జాబిల్లి!", "sub": "Cha Chha Ja Jha Nya — Come dear Moon!"},
            {"line": "తెలుగు భాష తేనెల వాగు — చదువుకుందాం ప్రతి రోజూ!", "sub": "Telugu is a stream of honey — Let's read every day!"},
        ],
    },
    {
        "id": "en_abc_rhythm",
        "title": "English Alphabet & Phonics Song (A to Z)",
        "language": "English",
        "category": "Alphabet Song",
        "age_band": "Classes 1–3",
        "tempo_bpm": 108,
        "melody_hz": [261.63, 261.63, 392.00, 392.00, 440.00, 440.00, 392.00],
        "lyrics": [
            {"line": "A B C D E F G — Come and sing along with me!", "sub": "A says /æ/ for Apple, B says /b/ for Ball"},
            {"line": "H I J K L M N O P — Learning letters happily!", "sub": "Every letter has a sound, let's read them all!"},
            {"line": "Q R S T U and V — W X Y and Z!", "sub": "Clap your hands and tap your feet to the ABC beat!"},
            {"line": "Now I know my A B C — Next time won't you read with me!", "sub": "Vowels are A, E, I, O, U — Shining bright for me and you!"},
        ],
    },
    {
        "id": "en_phonics_chant",
        "title": "Phonics Sound Blending Chant",
        "language": "English",
        "category": "Phonics Song",
        "age_band": "Classes 1–5",
        "tempo_bpm": 96,
        "melody_hz": [329.63, 349.23, 392.00, 329.63, 293.66, 329.63, 261.63],
        "lyrics": [
            {"line": "C says /k/, A says /æ/, T says /t/ — Put them together: CAT, CAT, CAT!", "sub": "Blend the sounds from left to right!"},
            {"line": "S says /s/, U says /ʌ/, N says /n/ — Bright and warm: SUN, SUN, SUN!", "sub": "Hear the vowel in the middle!"},
            {"line": "S and H together say /ʃ/ — Like a gentle SHIP on the sea!", "sub": "Digraphs make one special sound!"},
            {"line": "C and H together say /tʃ/ — Sit on a cozy CHAIR with me!", "sub": "Sound it out and blend it strong!"},
        ],
    },
    {
        "id": "te_chandamama_rhyme",
        "title": "చందమామ రావే (Chandamama Raave - Classic Rhyme)",
        "language": "Telugu",
        "category": "Educational Rhyme",
        "age_band": "Classes 1–5",
        "tempo_bpm": 92,
        "melody_hz": [392.00, 349.23, 329.63, 293.66, 329.63, 349.23, 392.00],
        "lyrics": [
            {"line": "చందమామ రావే జాబిల్లి రావే!", "sub": "Chandamama raave jaabilli raave! (Come, dear Moon!)"},
            {"line": "కొండెక్కి రావే కోటి పూలు తేవే!", "sub": "Kondekki raave koti poolu teve! (Climb the hill and bring a crore flowers!)"},
            {"line": "బండి మీద రావే బంతి పూలు తేవే!", "sub": "Bandi meeda raave banthi poolu teve! (Come on a cart and bring marigolds!)"},
            {"line": "తేనె పట్టు తేవే తెలుగు నేర్పవే!", "sub": "Thene pattu teve Telugu nerpave! (Bring sweet honey and teach us Telugu!)"},
        ],
    },
    {
        "id": "bilingual_vocab_song",
        "title": "Nature Vocabulary Song (ప్రకృతి పదాలు)",
        "language": "English",
        "category": "Vocabulary Song",
        "age_band": "Classes 2–7",
        "tempo_bpm": 100,
        "melody_hz": [293.66, 329.63, 392.00, 440.00, 392.00, 329.63, 293.66],
        "lyrics": [
            {"line": "Sun means సూర్యుడు, Moon means చంద్రుడు!", "sub": "Look up at the sky so bright!"},
            {"line": "Tree means చెట్టు, Flower means పువ్వు!", "sub": "Green and colorful in morning light!"},
            {"line": "Water means నీరు, River means నది!", "sub": "Flowing gently to the sea!"},
            {"line": "Book means పుస్తకం, School means బడి!", "sub": "Where we learn joyfully!"},
        ],
    },
]

# ============================================================================
# MODULE 5: INTERACTIVE LEARNING GAMES BANK
# ============================================================================

PICTURE_WORD_GAMES: List[Dict[str, Any]] = [
    # English
    {"language": "English", "difficulty": "Beginner", "emoji": "🍎", "word": "Apple", "options": ["Apple", "Ball", "Cat", "Dog"]},
    {"language": "English", "difficulty": "Beginner", "emoji": "🐘", "word": "Elephant", "options": ["Elephant", "Lion", "Tiger", "Fish"]},
    {"language": "English", "difficulty": "Beginner", "emoji": "🦚", "word": "Peacock", "options": ["Peacock", "Crow", "Sparrow", "Duck"]},
    {"language": "English", "difficulty": "Intermediate", "emoji": "🌈", "word": "Rainbow", "options": ["Rainbow", "Cloud", "Thunder", "River"]},
    {"language": "English", "difficulty": "Intermediate", "emoji": "🔭", "word": "Telescope", "options": ["Telescope", "Microscope", "Compass", "Clock"]},
    {"language": "English", "difficulty": "Advanced", "emoji": "🔬", "word": "Microscope", "options": ["Microscope", "Thermometer", "Barometer", "Periscope"]},
    # Telugu
    {"language": "Telugu", "difficulty": "Beginner", "emoji": "👩", "word": "అమ్మ", "options": ["అమ్మ", "నాన్న", "అక్క", "తమ్ముడు"]},
    {"language": "Telugu", "difficulty": "Beginner", "emoji": "🪷", "word": "కమలం", "options": ["కమలం", "గులాబీ", "మల్లె", "బంతి"]},
    {"language": "Telugu", "difficulty": "Beginner", "emoji": "🐄", "word": "ఆవు", "options": ["ఆవు", "మేక", "కుక్క", "పిల్లి"]},
    {"language": "Telugu", "difficulty": "Intermediate", "emoji": "📖", "word": "పుస్తకం", "options": ["పుస్తకం", "పలక", "పెన్ను", "బల్ల"]},
    {"language": "Telugu", "difficulty": "Intermediate", "emoji": "🏫", "word": "పాఠశాల", "options": ["పాఠశాల", "గ్రంథాలయం", "ఆసుపత్రి", "తోట"]},
    {"language": "Telugu", "difficulty": "Advanced", "emoji": "🦋", "word": "సీతాకోకచిలుక", "options": ["సీతాకోకచిలుక", "తుమ్మెద", "చిలుక", "నెమలి"]},
]

MISSING_LETTER_GAMES: List[Dict[str, Any]] = [
    {"language": "English", "difficulty": "Beginner", "masked": "C _ T", "hint": "🐱 Meows", "answer": "A", "options": ["A", "E", "I", "O"]},
    {"language": "English", "difficulty": "Beginner", "masked": "S _ N", "hint": "☀️ Shines in the sky", "answer": "U", "options": ["U", "A", "O", "I"]},
    {"language": "English", "difficulty": "Intermediate", "masked": "B _ O K", "hint": "📖 We read it", "answer": "O", "options": ["O", "A", "E", "U"]},
    {"language": "English", "difficulty": "Intermediate", "masked": "G A _ D E N", "hint": "🌻 Full of flowers", "answer": "R", "options": ["R", "L", "N", "T"]},
    {"language": "English", "difficulty": "Advanced", "masked": "S C I _ N C E", "hint": "🔬 Subject of experiments", "answer": "E", "options": ["E", "A", "I", "O"]},
    {"language": "Telugu", "difficulty": "Beginner", "masked": "క _ లం", "hint": "🪷 Lotus flower", "answer": "మ", "options": ["మ", "న", "ర", "త"]},
    {"language": "Telugu", "difficulty": "Beginner", "masked": "ప _ క", "hint": "📝 Slate", "answer": "ల", "options": ["ల", "క", "ట", "డ"]},
    {"language": "Telugu", "difficulty": "Intermediate", "masked": "పు _ కం", "hint": "📖 Book", "answer": "స్త", "options": ["స్త", "త్త", "క్క", "ప్ప"]},
    {"language": "Telugu", "difficulty": "Advanced", "masked": "గ్రం _ లయం", "hint": "🏛️ Library", "answer": "థా", "options": ["థా", "తా", "దా", "ధా"]},
]

WORD_BUILDING_GAMES: List[Dict[str, Any]] = [
    {"language": "English", "difficulty": "Beginner", "clue": "🐱 A furry pet", "target": "CAT", "tiles": ["T", "C", "A"]},
    {"language": "English", "difficulty": "Beginner", "clue": "🐟 Swims in water", "target": "FISH", "tiles": ["H", "F", "S", "I"]},
    {"language": "English", "difficulty": "Intermediate", "clue": "🌧️ Falls from clouds", "target": "RAIN", "tiles": ["N", "I", "R", "A"]},
    {"language": "English", "difficulty": "Advanced", "clue": "🌍 Our home world", "target": "PLANET", "tiles": ["T", "P", "N", "L", "E", "A"]},
    {"language": "Telugu", "difficulty": "Beginner", "clue": "🏠 Where we live", "target": "ఇల్లు", "tiles": ["ల్లు", "ఇ"]},
    {"language": "Telugu", "difficulty": "Beginner", "clue": "🪷 National flower", "target": "కమలం", "tiles": ["లం", "క", "మ"]},
    {"language": "Telugu", "difficulty": "Intermediate", "clue": "🏫 School", "target": "పాఠశాల", "tiles": ["శాల", "పా", "ఠ"]},
    {"language": "Telugu", "difficulty": "Advanced", "clue": "🌻 Nature / Garden", "target": "ప్రకృతి", "tiles": ["తి", "ప్ర", "కృ"]},
]

VOCABULARY_PUZZLE_GAMES: List[Dict[str, Any]] = [
    {"language": "English", "difficulty": "Beginner", "question": "What is the opposite of 'Happy'?", "options": ["Sad", "Fast", "Tall", "Bright"], "answer": "Sad"},
    {"language": "English", "difficulty": "Intermediate", "question": "Which word means 'a place full of books'?", "options": ["Library", "Kitchen", "Stadium", "Harbor"], "answer": "Library"},
    {"language": "English", "difficulty": "Advanced", "question": "Choose a synonym for 'Courageous':", "options": ["Brave", "Timid", "Silent", "Fragile"], "answer": "Brave"},
    {"language": "Telugu", "difficulty": "Beginner", "question": "'వెలుతురు' (Light) కు వ్యతిరేక పదం ఏది?", "options": ["చీకటి (Darkness)", "నీరు", "గాలి", "పండు"], "answer": "చీకటి (Darkness)"},
    {"language": "Telugu", "difficulty": "Intermediate", "question": "'పుస్తకాలు ఉండే స్థలం' ను ఏమంటారు?", "options": ["గ్రంథాలయం", "ఆసుపత్రి", "విమానాశ్రయం", "ఉద్యానవనం"], "answer": "గ్రంథాలయం"},
    {"language": "Telugu", "difficulty": "Advanced", "question": "'మిత్రుడు' పదానికి సమానార్థక పదం (Synonym) ఏది?", "options": ["స్నేహితుడు", "శత్రువు", "గురువు", "బాలుడు"], "answer": "స్నేహితుడు"},
]

COMPREHENSION_MINI_GAMES: List[Dict[str, Any]] = [
    {
        "language": "English",
        "difficulty": "Beginner",
        "story": "Raju has a little red kite. He flies it in the park when the wind blows.",
        "question": "Where does Raju fly his kite?",
        "options": ["In the park", "In the classroom", "Under a tree", "At night"],
        "answer": "In the park",
    },
    {
        "language": "English",
        "difficulty": "Intermediate",
        "story": "Rainwater harvesting saves every drop of rain from rooftops and sends it into underground tanks.",
        "question": "Where does rainwater go in harvesting?",
        "options": ["Into underground tanks", "Into plastic bags", "Into the desert", "Into chimneys"],
        "answer": "Into underground tanks",
    },
    {
        "language": "Telugu",
        "difficulty": "Beginner",
        "story": "రాము ప్రతిరోజూ ఉదయం తోటలో పూల మొక్కలకు నీరు పోస్తాడు. పూలు అందంగా వికసిస్తాయి.",
        "question": "రాము మొక్కలకు ఎప్పుడు నీరు పోస్తాడు?",
        "options": ["ఉదయం (Morning)", "రాత్రి (Night)", "మధ్యాహ్నం", "సాయంత్రం"],
        "answer": "ఉదయం (Morning)",
    },
    {
        "language": "Telugu",
        "difficulty": "Intermediate",
        "story": "సీత గ్రంథాలయం నుండి మంచి కథల పుస్తకం తెచ్చుకుంది. ఆమె తన తమ్ముడికి కథ చదివి వినిపించింది.",
        "question": "సీత పుస్తకం ఎక్కడి నుండి తెచ్చుకుంది?",
        "options": ["గ్రంథాలయం (Library)", "అంగడి", "తోట", "బస్సు"],
        "answer": "గ్రంథాలయం (Library)",
    },
]

# ============================================================================
# MODULE B: ILLUSTRATED TELUGU & ENGLISH STORIES CATALOG
# ============================================================================

ILLUSTRATED_STORIES_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "te_lion_mouse",
        "title": "సింహం మరియు ఎలుక (The Lion and the Mouse)",
        "language": "Telugu",
        "category": "Moral Stories",
        "grade_band": "Classes 1–4",
        "difficulty": "Beginner",
        "emojis": "🦁🐁🌳",
        "bg": "linear-gradient(135deg, #fff1f2 0%, #ffe4e6 100%)",
        "border": "#fb7185",
        "story_text": (
            "ఒక అడవిలో పెద్ద సింహం నిద్రపోతోంది. ఒక చిన్న ఎలుక దానిపై ఆడుకుంది. "
            "సింహం లేచి ఎలుకను పట్టుకుంది. నన్ను వదిలేయండి, నేను మీకు సహాయం చేస్తాను అని ఎలుక అంది. "
            "తరువాత ఒక రోజు సింహం వలలో చిక్కుకుంది. చిన్న ఎలుక తన పదునైన పళ్లతో వలను కొరికి సింహాన్ని కాపాడింది."
        ),
        "moral": "చిన్నవారైనా సరే సమయానికి సహాయం చేయగలరు. (Even the smallest friend can be a big help.)",
        "vocabulary": [
            {"word": "అడవి (Adavi)", "meaning": "Forest"},
            {"word": "సహాయం (Sahaayam)", "meaning": "Help"},
            {"word": "వల (Vala)", "meaning": "Net"},
        ],
        "comprehension": [
            {"q": "సింహాన్ని వల నుండి ఎవరు కాపాడారు?", "options": ["ఎలుక", "కుందేలు", "నక్క", "ఏనుగు"], "answer": "ఎలుక"},
            {"q": "ఎలుక వలను దేనితో కొరికింది?", "options": ["పదునైన పళ్లతో", "కాళ్లతో", "తోకతో", "కళ్ళతో"], "answer": "పదునైన పళ్లతో"},
        ],
    },
    {
        "id": "te_monkey_crocodile",
        "title": "కోతి – మొసలి (The Monkey and the Crocodile)",
        "language": "Telugu",
        "category": "Panchatantra",
        "grade_band": "Classes 3–7",
        "difficulty": "Intermediate",
        "emojis": "🐒🐊🌊",
        "bg": "linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%)",
        "border": "#34d399",
        "story_text": (
            "నది ఒడ్డున ఉన్న నేరేడు చెట్టుపై ఒక తెలివైన కోతి ఉండేది. నదిలోని మొసలితో దానికి స్నేహం ఏర్పడింది. "
            "కోతి రోజూ మొసలికి తీయని నేరేడు పండ్లు ఇచ్చేది. ఒకరోజు మొసలి కోతిని మోసం చేయాలని చూసింది. "
            "కానీ కోతి తెలివిగా నా గుండె చెట్టు మీదే ఉండిపోయింది అని చెప్పి తప్పించుకుంది."
        ),
        "moral": "ఆపద సమయంలో భయపడకుండా తెలివిగా ఆలోచించాలి. (Presence of mind saves us in danger.)",
        "vocabulary": [
            {"word": "స్నేహం (Sneham)", "meaning": "Friendship"},
            {"word": "తెలివైన (Telivaina)", "meaning": "Clever / Wise"},
            {"word": "నేరేడు పండ్లు", "meaning": "Jamun Fruits"},
        ],
        "comprehension": [
            {"q": "కోతి ఏ చెట్టుపై ఉండేది?", "options": ["నేరేడు చెట్టు", "మామిడి చెట్టు", "కొబ్బరి చెట్టు", "మర్రి చెట్టు"], "answer": "నేరేడు చెట్టు"},
            {"q": "కోతి ఆపద నుండి ఎలా తప్పించుకుంది?", "options": ["తెలివిగా ఆలోచించి", "నదిలో దూకి", "నిద్రపోయి", "అరిచి"], "answer": "తెలివిగా ఆలోచించి"},
        ],
    },
    {
        "id": "te_chandamama_bedtime",
        "title": "చందమామ – చిన్నారి కల (Moonlight Bedtime Tale)",
        "language": "Telugu",
        "category": "Bedtime Stories",
        "grade_band": "Classes 1–3",
        "difficulty": "Beginner",
        "emojis": "🌙⭐🛌",
        "bg": "linear-gradient(135deg, #eef2ff 0%, #e0e7ff 100%)",
        "border": "#818cf8",
        "story_text": (
            "రాత్రి ఆకాశంలో చందమామ వెండి దీపంలా వెలుగుతోంది. చిన్నారి అమ్ము కిటికీలోంచి నక్షత్రాలను లెక్కిస్తోంది. "
            "చల్లని గాలి వీస్తుండగా అమ్ము హాయిగా నిద్రలోకి జారుకుంది. కలలో చందమామ ఆమెకు మంచి కథలు చెప్పింది."
        ),
        "moral": "ప్రశాంతమైన మనసుతో నిద్రపోతే మంచి కలలు వస్తాయి. (A peaceful heart brings sweet dreams.)",
        "vocabulary": [
            {"word": "చందమామ (Chandamama)", "meaning": "Moon"},
            {"word": "నక్షత్రాలు (Nakshatralu)", "meaning": "Stars"},
            {"word": "వెండి దీపం", "meaning": "Silver Lamp"},
        ],
        "comprehension": [
            {"q": "చిన్నారి అమ్ము కిటికీలోంచి ఏమి లెక్కిస్తోంది?", "options": ["నక్షత్రాలు", "పక్షులు", "చెట్లు", "పువ్వులు"], "answer": "నక్షత్రాలు"},
            {"q": "చందమామ దేనిలా వెలుగుతోంది?", "options": ["వెండి దీపంలా", "సూర్యుడిలా", "మంటలా", "మేఘంలా"], "answer": "వెండి దీపంలా"},
        ],
    },
    {
        "id": "en_thirsty_crow",
        "title": "The Thirsty Crow",
        "language": "English",
        "category": "Moral Stories",
        "grade_band": "Classes 1–4",
        "difficulty": "Beginner",
        "emojis": "🐦💧🪨",
        "bg": "linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%)",
        "border": "#38bdf8",
        "story_text": (
            "On a hot summer day, a thirsty crow looked everywhere for water. "
            "At last he found a tall pot with a little water at the bottom. "
            "He picked up small pebbles one by one and dropped them into the pot. "
            "Soon the water rose to the top, and the clever crow drank happily."
        ),
        "moral": "Where there is a will, there is a way. Smart thinking solves hard problems.",
        "vocabulary": [
            {"word": "Thirsty", "meaning": "Needing water to drink"},
            {"word": "Pebbles", "meaning": "Small smooth stones"},
            {"word": "Bottom", "meaning": "The lowest part"},
        ],
        "comprehension": [
            {"q": "What did the crow drop into the pot?", "options": ["Small pebbles", "Dry leaves", "Twigs", "Sand"], "answer": "Small pebbles"},
            {"q": "Why couldn't the crow drink at first?", "options": ["The water was too low", "The pot was empty", "It was raining", "The pot had a lid"], "answer": "The water was too low"},
        ],
    },
    {
        "id": "en_wise_tortoise",
        "title": "The Wise Tortoise & The Hare",
        "language": "English",
        "category": "Folk Tales",
        "grade_band": "Classes 2–6",
        "difficulty": "Intermediate",
        "emojis": "🐢🐇🏁",
        "bg": "linear-gradient(135deg, #fef9c3 0%, #fde68a 100%)",
        "border": "#f59e0b",
        "story_text": (
            "A speedy hare laughed at a slow tortoise and challenged him to a race. "
            "The hare ran very fast and soon stopped under a shady tree to take a nap. "
            "The tortoise walked steadily without stopping and crossed the finish line first!"
        ),
        "moral": "Slow and steady wins the race.",
        "vocabulary": [
            {"word": "Steadily", "meaning": "At a regular, continuous pace"},
            {"word": "Shady", "meaning": "Sheltered from bright sun"},
            {"word": "Challenge", "meaning": "Invite to a contest"},
        ],
        "comprehension": [
            {"q": "Why did the hare lose the race?", "options": ["He stopped to take a nap", "He got lost", "He hurt his foot", "He ran backwards"], "answer": "He stopped to take a nap"},
            {"q": "What lesson does this story teach?", "options": ["Slow and steady wins the race", "Never run fast", "Trees are dangerous", "Sleep all day"], "answer": "Slow and steady wins the race"},
        ],
    },
    {
        "id": "en_starry_garden",
        "title": "The Whispering Starry Garden",
        "language": "English",
        "category": "Bedtime Stories",
        "grade_band": "Classes 3–8",
        "difficulty": "Advanced",
        "emojis": "🌌🌺🦋",
        "bg": "linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%)",
        "border": "#a855f7",
        "story_text": (
            "Every night when the village fell asleep, Mia's garden glowed softly with fireflies. "
            "The jasmine flowers shared sweet stories with the silver moonbeams, while gentle breezes hummed a lullaby. "
            "Mia smiled from her cozy bed, grateful for the peaceful magic of nature."
        ),
        "moral": "Gratitude and curiosity help us notice the quiet beauty around us.",
        "vocabulary": [
            {"word": "Fireflies", "meaning": "Insects that glow softly at night"},
            {"word": "Lullaby", "meaning": "A gentle song sung to help someone sleep"},
            {"word": "Grateful", "meaning": "Feeling thankful"},
        ],
        "comprehension": [
            {"q": "What lit up Mia's garden at night?", "options": ["Fireflies", "Streetlights", "Bonfires", "Lanterns"], "answer": "Fireflies"},
            {"q": "What did the gentle breezes do?", "options": ["Hummed a lullaby", "Blew away flowers", "Brought heavy rain", "Woke the village"], "answer": "Hummed a lullaby"},
        ],
    },
]

# ============================================================================
# MODULE D: MEMORY MATCH & SENTENCE ARRANGEMENT GAMES
# ============================================================================

MEMORY_MATCH_SETS: Dict[str, List[Dict[str, str]]] = {
    "Telugu": [
        {"id": "m1", "front": "అ", "match": "👩 అమ్మ"},
        {"id": "m2", "front": "ఆ", "match": "🐄 ఆవు"},
        {"id": "m3", "front": "ఇ", "match": "🏠 ఇల్లు"},
        {"id": "m4", "front": "క", "match": "🪷 కమలం"},
    ],
    "English": [
        {"id": "e1", "front": "A", "match": "🍎 Apple"},
        {"id": "e2", "front": "B", "match": "⚽ Ball"},
        {"id": "e3", "front": "E", "match": "🐘 Elephant"},
        {"id": "e4", "front": "S", "match": "☀️ Sun"},
    ],
}

SENTENCE_ARRANGEMENT_GAMES: List[Dict[str, Any]] = [
    {"language": "English", "difficulty": "Beginner", "clue": "🐱 A happy pet", "words": ["The", "cat", "is", "happy"], "scrambled": ["happy", "The", "is", "cat"]},
    {"language": "English", "difficulty": "Intermediate", "clue": "📖 Reading habit", "words": ["We", "read", "good", "books", "daily"], "scrambled": ["daily", "books", "We", "good", "read"]},
    {"language": "English", "difficulty": "Advanced", "clue": "🌧️ Saving water", "words": ["Rainwater", "harvesting", "protects", "our", "future"], "scrambled": ["future", "protects", "Rainwater", "our", "harvesting"]},
    {"language": "Telugu", "difficulty": "Beginner", "clue": "🪷 Beautiful flower", "words": ["కమలం", "చాలా", "అందంగా", "ఉంది"], "scrambled": ["ఉంది", "కమలం", "అందంగా", "చాలా"]},
    {"language": "Telugu", "difficulty": "Intermediate", "clue": "🏫 Going to school", "words": ["నేను", "రోజూ", "పాఠశాలకు", "వెళ్తాను"], "scrambled": ["వెళ్తాను", "నేను", "పాఠశాలకు", "రోజూ"]},
    {"language": "Telugu", "difficulty": "Advanced", "clue": "🏛️ Knowledge in library", "words": ["గ్రంథాలయంలో", "ఎన్నో", "మంచి", "పుస్తకాలు", "ఉన్నాయి"], "scrambled": ["ఉన్నాయి", "పుస్తకాలు", "గ్రంథాలయంలో", "మంచి", "ఎన్నో"]},
]


