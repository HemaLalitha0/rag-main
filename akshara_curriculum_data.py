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
            {"line": "Sun means సూర్యుడు, Moon means చంద్రుడు!", "sub": "Look up at the sky so bright!", "start_ms": 0, "end_ms": 3800},
            {"line": "Tree means చెట్టు, Flower means పువ్వు!", "sub": "Green and colorful in morning light!", "start_ms": 3800, "end_ms": 7600},
            {"line": "Water means నీరు, River means నది!", "sub": "Flowing gently to the sea!", "start_ms": 7600, "end_ms": 11400},
            {"line": "Book means పుస్తకం, School means బడి!", "sub": "Where we learn joyfully!", "start_ms": 11400, "end_ms": 15200},
        ],
    },
    {
        "id": "te_guninthalu_song",
        "title": "గుణింతాల గీతం (Telugu Guninthalu Sound Song)",
        "language": "Telugu",
        "category": "Phonics Song",
        "age_band": "Classes 1–4",
        "tempo_bpm": 94,
        "audio_mode": "instrumental_synthesized",
        "learning_objective": "Distinguish short & long Telugu vowel markers (గుణింతాలు) accurately.",
        "shelf_tags": ["Featured", "Telugu Rhymes", "Phonics Songs", "Daily Musical Challenge"],
        "melody_hz": [261.63, 293.66, 329.63, 392.00, 329.63, 293.66],
        "lyrics": [
            {"line": "క కా కి కీ — తలకట్టు దీర్ఘం గుడి గుడిదీర్ఘం!", "sub": "Ka Kaa Ki Kee — Short and long vowel markers!", "start_ms": 0, "end_ms": 4000},
            {"line": "కు కూ కృ కౄ — కొమ్ము కొమ్ముదీర్ఘం కలుపుదాం!", "sub": "Ku Koo Kru Kroo — Blend the sound smoothly!", "start_ms": 4000, "end_ms": 8000},
            {"line": "కె కే కై కొ కో కౌ — స్వరాలన్నీ పాడుదాం!", "sub": "Ke Kae Kai Ko Koh Kau — Sing all vowel forms!", "start_ms": 8000, "end_ms": 12000},
        ],
    },
    {
        "id": "te_numbers_fruits_song",
        "title": "సంఖ్యలు, పండ్లు & రంగుల పాట (Numbers, Fruits & Colors)",
        "language": "Telugu",
        "category": "Numbers and Counting",
        "age_band": "Pre-Primary–Class 2",
        "tempo_bpm": 102,
        "audio_mode": "instrumental_synthesized",
        "learning_objective": "Count 1-5 in Telugu while naming colorful fruits and vegetables.",
        "shelf_tags": ["Telugu Rhymes", "Numbers and Counting", "Colors and Shapes", "Vocabulary Song"],
        "melody_hz": [293.66, 329.63, 349.23, 392.00, 440.00, 392.00],
        "lyrics": [
            {"line": "ఒకటి ఎర్రని ఆపిల్ పండు — రెండు పసుపు అరటి పండ్లు!", "sub": "1 Red Apple — 2 Yellow Bananas!", "start_ms": 0, "end_ms": 4000},
            {"line": "మూడు పచ్చని మామిడి కాయలు — నాలుగు నారింజ పండ్లు!", "sub": "3 Green Mangoes — 4 Orange Oranges!", "start_ms": 4000, "end_ms": 8000},
            {"line": "ఐదు నీలం ఆకాశపు రంగులు — లెక్కిస్తూ పాడుకుందాం!", "sub": "5 Sky-Blue Wonders — Sing & count together!", "start_ms": 8000, "end_ms": 12000},
        ],
    },
    {
        "id": "en_animals_action_song",
        "title": "Jungle Animals & Action Rhyme",
        "language": "English",
        "category": "Animals and Nature",
        "age_band": "Pre-Primary–Class 3",
        "tempo_bpm": 108,
        "audio_mode": "instrumental_synthesized",
        "learning_objective": "Connect action verbs and animal vocabulary with rhythmic listening.",
        "shelf_tags": ["Featured", "English Rhymes", "Animals and Nature", "Action Songs"],
        "melody_hz": [261.63, 329.63, 392.00, 523.25, 392.00, 329.63],
        "lyrics": [
            {"line": "Hop like a happy frog, jump high to the sky!", "sub": "Act it out as you sing!", "start_ms": 0, "end_ms": 3600},
            {"line": "Stomp like a gentle elephant walking by!", "sub": "Count each steady beat!", "start_ms": 3600, "end_ms": 7200},
            {"line": "Flap like a colorful parrot flying free!", "sub": "Learn animal action words with glee!", "start_ms": 7200, "end_ms": 10800},
        ],
    },
    {
        "id": "te_neethi_story_song",
        "title": "సత్యం - స్నేహం నీతి గీతం (Moral & Story Song)",
        "language": "Telugu",
        "category": "Educational Story Songs",
        "age_band": "Classes 3–6",
        "tempo_bpm": 90,
        "audio_mode": "instrumental_synthesized",
        "learning_objective": "Understand moral values and multi-syllable Telugu words in song form.",
        "shelf_tags": ["Telugu Rhymes", "Educational Story Songs", "Bilingual Songs"],
        "melody_hz": [329.63, 293.66, 261.63, 293.66, 329.63, 392.00],
        "lyrics": [
            {"line": "నిజాయితీతో మాట్లాడితే అందరూ మెచ్చుకుంటారు!", "sub": "Speaking with honesty earns everyone's respect.", "start_ms": 0, "end_ms": 4200},
            {"line": "స్నేహంతో కలిసి పనిచేస్తే ఏ కష్టమైనా గెలుస్తాము!", "sub": "Working together in friendship overcomes any challenge.", "start_ms": 4200, "end_ms": 8400},
        ],
    },
    {
        "id": "en_secondary_prosody_verse",
        "title": "Rhythm, Meter & Poetic Fluency (Classes 6–10)",
        "language": "English",
        "category": "Educational Story Songs",
        "age_band": "Classes 6–10",
        "tempo_bpm": 88,
        "audio_mode": "instrumental_synthesized",
        "learning_objective": "Practice stressed syllables, poetic meter, and fluent clause phrasing.",
        "shelf_tags": ["Featured", "English Rhymes", "Educational Story Songs"],
        "melody_hz": [220.00, 261.63, 329.63, 293.66, 261.63, 220.00],
        "lyrics": [
            {"line": "Across the silent horizon, steady constellations glow,", "sub": "Notice the rising cadence and pause after 'horizon'.", "start_ms": 0, "end_ms": 4200},
            {"line": "Each rhythmic syllable guides the clarity of thought and flow.", "sub": "Articulate multisyllabic words ('constellations', 'clarity') smoothly.", "start_ms": 4200, "end_ms": 8400},
        ],
    },
    {
        "id": "te_secondary_padya_rhythm",
        "title": "తెలుగు పద్య ఛందస్సు & భావ గీతం (Classes 6–10)",
        "language": "Telugu",
        "category": "Educational Story Songs",
        "age_band": "Classes 6–10",
        "tempo_bpm": 86,
        "audio_mode": "instrumental_synthesized",
        "learning_objective": "తెలుగు పద్య పాదాలలోని యతి, ప్రాస మరియు స్పష్టమైన ఉచ్చారణ సాధన.",
        "shelf_tags": ["Telugu Rhymes", "Educational Story Songs"],
        "melody_hz": [246.94, 293.66, 329.63, 392.00, 329.63, 293.66],
        "lyrics": [
            {"line": "విద్య వినయమును నేర్పును — జ్ఞానదీపము వెలిగించును!", "sub": "Education teaches humility and lights the lamp of wisdom.", "start_ms": 0, "end_ms": 4400},
            {"line": "నిరంతర సాధనతో భాషా నైపుణ్యము వికసించును!", "sub": "Continuous practice blossoms language mastery.", "start_ms": 4400, "end_ms": 8800},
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




# ============================================================================
# PRIORITY 1: MULTI-PAGE ILLUSTRATED PICTURE BOOKS (STORYWEAVER STYLE)
# ============================================================================

def _scene_svg(bg_top: str, bg_bot: str, main_emoji: str, side_emoji: str, label: str) -> str:
    """Generate a unique, colorful SVG scene illustration for each picture-book page."""
    return f"""
    <svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:210px;border-radius:18px;box-shadow:0 6px 16px rgba(15,23,42,0.12);">
      <defs>
        <linearGradient id="g_{abs(hash(label)) % 10000}" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="{bg_top}"/>
          <stop offset="100%" stop-color="{bg_bot}"/>
        </linearGradient>
      </defs>
      <rect width="600" height="220" rx="18" fill="url(#g_{abs(hash(label)) % 10000})"/>
      <circle cx="85" cy="52" r="28" fill="rgba(255,255,255,0.45)"/>
      <circle cx="115" cy="56" r="20" fill="rgba(255,255,255,0.45)"/>
      <circle cx="515" cy="48" r="24" fill="rgba(253,224,71,0.75)"/>
      <path d="M0 170 Q150 135 300 165 T600 160 L600 220 L0 220 Z" fill="rgba(255,255,255,0.28)"/>
      <text x="235" y="135" font-size="78" text-anchor="middle">{main_emoji}</text>
      <text x="385" y="140" font-size="60" text-anchor="middle">{side_emoji}</text>
      <rect x="18" y="176" width="564" height="30" rx="12" fill="rgba(15,23,42,0.52)"/>
      <text x="300" y="196" font-size="15" font-weight="bold" fill="#ffffff" text-anchor="middle" font-family="Nunito, Noto Sans Telugu, sans-serif">{label}</text>
    </svg>
    """


PICTURE_BOOKS_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "pb_lion_mouse_te",
        "title": "సింహం మరియు ఎలుక (The Lion & The Mouse)",
        "language": "Telugu",
        "category": "Moral Stories",
        "grade_band": "Classes 1–4",
        "difficulty": "Beginner",
        "cover_emoji": "🦁🐁",
        "pages": [
            {"page_num": 1, "text": "ఒక పచ్చని అడవిలో పెద్ద సింహం చెట్టు నీడలో హాయిగా నిద్రపోతోంది.", "svg": _scene_svg("#bae6fd", "#86efac", "🦁", "🌳", "Page 1: అడవిలో నిద్రపోతున్న సింహం"), "vocab": "అడవి (Forest) • నీడ (Shade)"},
            {"page_num": 2, "text": "అప్పుడు ఒక చిన్ని ఎలుక సింహం పైకి ఎక్కి ఆడుకోవడం మొదలుపెట్టింది.", "svg": _scene_svg("#fef3c7", "#fdba74", "🐁", "🦁", "Page 2: సింహంపై ఆడుతున్న ఎలుక"), "vocab": "చిన్ని (Little) • ఆడుకోవడం (Playing)"},
            {"page_num": 3, "text": "సింహం నిద్ర లేచి కోపంతో ఎలుకను పట్టుకుంది. నన్ను వదిలేయండి అని ఎలుక వేడుకుంది.", "svg": _scene_svg("#fee2e2", "#fca5a5", "🦁", "🙏", "Page 3: ఎలుక వేడుకోలు"), "vocab": "కోపం (Anger) • వేడుకుంది (Pleaded)"},
            {"page_num": 4, "text": "కొన్ని రోజుల తర్వాత సింహం వేటగాడి వలలో చిక్కుకుంది. ఎలుక వలను కొరికి సింహాన్ని కాపాడింది!", "svg": _scene_svg("#dcfce7", "#6ee7b7", "🕸️", "🐁", "Page 4: వల కొరికి కాపాడిన ఎలుక"), "vocab": "వల (Net) • కాపాడింది (Saved)"},
        ],
        "moral": "చిన్నవారైనా సరే సమయానికి పెద్ద సహాయం చేయగలరు.",
        "comprehension": [
            {"q": "సింహం ఎక్కడ నిద్రపోతోంది?", "options": ["చెట్టు నీడలో", "నదిలో", "గుహలో", "ఇంట్లో"], "answer": "చెట్టు నీడలో"},
            {"q": "సింహాన్ని వల నుండి ఎవరు కాపాడారు?", "options": ["చిన్ని ఎలుక", "కుందేలు", "నక్క", "పులి"], "answer": "చిన్ని ఎలుక"},
        ],
    },
    {
        "id": "pb_monkey_croc_te",
        "title": "కోతి – మొసలి (Panchatantra Tale)",
        "language": "Telugu",
        "category": "Panchatantra",
        "grade_band": "Classes 3–7",
        "difficulty": "Intermediate",
        "cover_emoji": "🐒🐊",
        "pages": [
            {"page_num": 1, "text": "నది ఒడ్డున ఉన్న నేరేడు చెట్టుపై ఒక తెలివైన కోతి నివసించేది.", "svg": _scene_svg("#bae6fd", "#6ee7b7", "🐒", "🌳", "Page 1: నేరేడు చెట్టుపై కోతి"), "vocab": "ఒడ్డు (Bank) • తెలివైన (Wise)"},
            {"page_num": 2, "text": "నదిలో ఉండే మొసలితో కోతికి మంచి స్నేహం ఏర్పడింది. కోతి రోజూ తీయని పండ్లు ఇచ్చేది.", "svg": _scene_svg("#cffafe", "#38bdf8", "🐊", "🍇", "Page 2: మొసలికి పండ్లు ఇచ్చే కోతి"), "vocab": "స్నేహం (Friendship) • తీయని (Sweet)"},
            {"page_num": 3, "text": "ఒకరోజు మొసలి కోతిని మోసం చేయాలని నది మధ్యలోకి తీసుకెళ్లింది.", "svg": _scene_svg("#e0e7ff", "#818cf8", "🌊", "🐊", "Page 3: నది మధ్యలో మొసలి"), "vocab": "మోసం (Trick) • మధ్యలో (Middle)"},
            {"page_num": 4, "text": "కోతి తెలివిగా నా గుండె చెట్టు మీదే ఉంది అని చెప్పి తిరిగి చెట్టుపైకి ఎక్కి ప్రాణాలు కాపాడుకుంది!", "svg": _scene_svg("#fef9c3", "#fde047", "🐒", "🎉", "Page 4: తెలివిగా తప్పించుకున్న కోతి"), "vocab": "గుండె (Heart) • ప్రాణాలు (Life)"},
        ],
        "moral": "ఆపద సమయంలో భయపడకుండా తెలివిగా ఆలోచించాలి.",
        "comprehension": [
            {"q": "కోతి మొసలికి ఏ పండ్లు ఇచ్చేది?", "options": ["నేరేడు పండ్లు", "మామిడి పండ్లు", "అరటి పండ్లు", "ఆపిల్"], "answer": "నేరేడు పండ్లు"},
            {"q": "కోతి ఎలా తప్పించుకుంది?", "options": ["తెలివిగా ఆలోచించి", "నదిలో ఈది", "అరిచి", "నిద్రపోయి"], "answer": "తెలివిగా ఆలోచించి"},
        ],
    },
    {
        "id": "pb_thirsty_crow_en",
        "title": "The Thirsty Crow",
        "language": "English",
        "category": "Moral Stories",
        "grade_band": "Classes 1–4",
        "difficulty": "Beginner",
        "cover_emoji": "🐦💧",
        "pages": [
            {"page_num": 1, "text": "On a hot summer afternoon, a thirsty crow flew across the fields looking for water.", "svg": _scene_svg("#fef08a", "#fdba74", "🐦", "☀️", "Page 1: Flying in the hot sun"), "vocab": "Thirsty (Needing water) • Fields (Open land)"},
            {"page_num": 2, "text": "Soon he spotted a tall clay pot under a shady tree, with just a little water at the bottom.", "svg": _scene_svg("#e0f2fe", "#bae6fd", "🏺", "🌳", "Page 2: A tall pot with little water"), "vocab": "Spotted (Saw) • Bottom (Lowest part)"},
            {"page_num": 3, "text": "The clever crow picked up smooth pebbles one by one and dropped them into the pot.", "svg": _scene_svg("#dcfce7", "#86efac", "🐦", "🪨", "Page 3: Dropping pebbles into the pot"), "vocab": "Pebbles (Small stones) • Clever (Smart)"},
            {"page_num": 4, "text": "The water rose higher and higher! The crow drank happily and flew away refreshed.", "svg": _scene_svg("#dbeafe", "#60a5fa", "💧", "😊", "Page 4: Water rises to the top!"), "vocab": "Rose (Went up) • Refreshed (Full of energy)"},
        ],
        "moral": "Where there is a will, there is a way.",
        "comprehension": [
            {"q": "What did the crow drop into the pot?", "options": ["Smooth pebbles", "Dry leaves", "Twigs", "Feathers"], "answer": "Smooth pebbles"},
            {"q": "What happened when pebbles were dropped?", "options": ["The water rose up", "The pot broke", "The water vanished", "It started raining"], "answer": "The water rose up"},
        ],
    },
    {
        "id": "pb_wise_tortoise_en",
        "title": "The Wise Tortoise & The Hare",
        "language": "English",
        "category": "Folk Tales",
        "grade_band": "Classes 2–6",
        "difficulty": "Intermediate",
        "cover_emoji": "🐢🐇",
        "pages": [
            {"page_num": 1, "text": "A boastful hare teased a gentle tortoise for walking slowly and challenged him to a race.", "svg": _scene_svg("#fce7f3", "#fbcfe8", "🐇", "🐢", "Page 1: The race challenge"), "vocab": "Boastful (Proud) • Challenged (Invited to compete)"},
            {"page_num": 2, "text": "When the race began, the hare dashed ahead like the wind while the tortoise walked steadily.", "svg": _scene_svg("#fef9c3", "#fde68a", "💨", "🐇", "Page 2: Hare dashes ahead"), "vocab": "Dashed (Ran fast) • Steadily (At a steady pace)"},
            {"page_num": 3, "text": "Feeling too confident, the hare lay down under a cool tree and fell fast asleep.", "svg": _scene_svg("#e0e7ff", "#c7d2fe", "😴", "🌳", "Page 3: Hare takes a nap"), "vocab": "Confident (Sure) • Nap (Short sleep)"},
            {"page_num": 4, "text": "The tortoise never stopped! Step by step, he crossed the finish line and won the trophy.", "svg": _scene_svg("#dcfce7", "#34d399", "🐢", "🏆", "Page 4: Tortoise wins the race!"), "vocab": "Trophy (Winner's prize) • Crossed (Passed)"},
        ],
        "moral": "Slow and steady wins the race.",
        "comprehension": [
            {"q": "Why did the hare lose the race?", "options": ["He stopped to sleep", "He ran the wrong way", "He forgot the path", "He helped the tortoise"], "answer": "He stopped to sleep"},
            {"q": "How did the tortoise win?", "options": ["By walking steadily without stopping", "By taking a shortcut", "By riding a bicycle", "By waking the hare"], "answer": "By walking steadily without stopping"},
        ],
    },
]

# ============================================================================
# TELUGU GRAMMAR, PROVERBS (SAAMETHALU) & RIDDLES (PODUPU KATHALU)
# ============================================================================

TELUGU_GRAMMAR_DATA: Dict[str, List[Dict[str, Any]]] = {
    "Sandhulu": [
        {"name": "సవర్ణదీర్ఘ సంధి (Savarna Deergha Sandhi)", "rule": "అ, ఇ, ఉ, ఋ లకు సవర్ణమైన అచ్చులు పరమైతే దీర్ఘం వస్తుంది.", "example": "రామ + ఆలయం = రామాలయం (అ + ఆ = ఆ)", "question": "'విద్యా + అర్థి' కలిపితే ఏమవుతుంది?", "options": ["విద్యార్థి", "విద్యేర్థి", "విద్యోర్థి", "విద్యావతి"], "answer": "విద్యార్థి"},
        {"name": "గుణ సంధి (Guna Sandhi)", "rule": "అకారానికి ఇ, ఉ, ఋ లు పరమైతే ఏ, ఓ, అర్ లు వస్తాయి.", "example": "మహా + ఈశుడు = మహేశుడు (ఆ + ఈ = ఏ)", "question": "'సూర్య + ఉదయం' ఏ సంధి?", "options": ["గుణ సంధి", "సవర్ణదీర్ఘ సంధి", "ఉత్వ సంధి", "ఇత్వ సంధి"], "answer": "గుణ సంధి"},
        {"name": "ఉత్వ సంధి (Utva Sandhi)", "rule": "ఉత్తునకు అచ్చు పరమైతే సంధి నిత్యము.", "example": "రాముడు + అతడు = రాముడతడు", "question": "'అతడు + ఎక్కడ' కలిపితే ఏమవుతుంది?", "options": ["అతడెక్కడ", "అతడుక్కడ", "అతడొక్కడ", "అతదాక్కడ"], "answer": "అతడెక్కడ"},
    ],
    "Samasaalu": [
        {"name": "ద్వంద్వ సమాసం (Dvandva Samasam)", "rule": "రెండు పదాలకు సమాన ప్రాధాన్యత ఉంటుంది.", "example": "తల్లిదండ్రులు = తల్లియును తండ్రియును", "question": "'రామలక్ష్మణులు' ఏ సమాసం?", "options": ["ద్వంద్వ సమాసం", "ద్విగు సమాసం", "తత్పురుష సమాసం", "బహువ్రీహి"], "answer": "ద్వంద్వ సమాసం"},
        {"name": "ద్విగు సమాసం (Dvigu Samasam)", "rule": "మొదటి పదం సంఖ్యను (Number) సూచిస్తుంది.", "example": "ముల్లోకాలు = మూడు లోకాలు", "question": "'సప్తర్షులు' (ఏడుగురు ఋషులు) ఏ సమాసం?", "options": ["ద్విగు సమాసం", "ద్వంద్వ సమాసం", "కర్మధారయ సమాసం", "అవ్యయీభావ"], "answer": "ద్విగు సమాసం"},
        {"name": "తత్పురుష సమాసం (Tatpurusha Samasam)", "rule": "ఉత్తర పద ప్రాధాన్యత గలది.", "example": "రాజభవనం = రాజు యొక్క భవనం", "question": "'దేశభక్తి' (దేశం పట్ల భక్తి) ఏ సమాసం?", "options": ["తత్పురుష సమాసం", "ద్వంద్వ సమాసం", "ద్విగు సమాసం", "బహువ్రీహి"], "answer": "తత్పురుష సమాసం"},
    ],
    "Saamethalu": [
        {"proverb": "చేతులు కాలాక ఆకులు పట్టుకున్నట్లు", "meaning": "నష్టం జరిగిన తర్వాత జాగ్రత్త పడితే ప్రయోజనం ఉండదు. (Closing the stable door after the horse has bolted.)"},
        {"proverb": "ఆరోగ్యమే మహాభాగ్యం", "meaning": "మంచి ఆరోగ్యమే అసలైన సంపద. (Health is wealth.)"},
        {"proverb": "కలిసి ఉంటే కలదు సుఖం", "meaning": "ఐకమత్యంతో ఉంటే అందరూ సంతోషంగా ఉంటారు. (Unity is strength.)"},
        {"proverb": "అతి సర్వత్ర వర్జయేత్", "meaning": "ఏదైనా మితిమీరి ఉండకూడదు. (Moderation in everything.)"},
    ],
    "PodupuKathalu": [
        {"riddle": "తెల్లని పొలంలో నల్లని విత్తనాలు — చేత్తో చల్లుతారు, నోటితో ఏరుతారు. ఏమిటది?", "options": ["పుస్తకం / అక్షరాలు (Book & Letters)", "మొక్కజొన్న", "ఆకాశం", "వెన్నెల"], "answer": "పుస్తకం / అక్షరాలు (Book & Letters)"},
        {"riddle": "అడవిలో పుట్టింది, అడవిలో పెరిగింది, మా ఇంటికి వచ్చింది, తైతక్కలాడింది. ఏమిటది?", "options": ["కవ్వం (Churning Stick)", "సింహం", "పులి", "మేఘం"], "answer": "కవ్వం (Churning Stick)"},
        {"riddle": "కాళ్లు లేవు కానీ నడుస్తుంది, కళ్లు లేవు కానీ ఏడుస్తుంది. ఏమిటది?", "options": ["మేఘం (Cloud)", "నది", "గాలి", "రైలు"], "answer": "మేఘం (Cloud)"},
    ],
}

# ============================================================================
# PRIORITY 4: ROBOT BUDDY REWARD SHOP CATALOG
# ============================================================================

ROBOT_REWARD_ITEMS: List[Dict[str, Any]] = [
    {"id": "outfit_space", "name": "Space Explorer Suit", "category": "outfit", "icon": "👨‍🚀", "cost": 5, "desc": "Shiny astronaut badge for your Robot Buddy!"},
    {"id": "outfit_scholar", "name": "Golden Scholar Cap", "category": "outfit", "icon": "🎓", "cost": 10, "desc": "Wise graduation cap for top readers!"},
    {"id": "outfit_hero", "name": "Super Reader Cape", "category": "outfit", "icon": "🦸", "cost": 15, "desc": "Heroic cape unlocked by dedicated learners!"},
    {"id": "sticker_star", "name": "Shining Gold Star", "category": "sticker", "icon": "🌟", "cost": 3, "desc": "Bright star sticker on your buddy card."},
    {"id": "sticker_lotus", "name": "Telugu Lotus Crest", "category": "sticker", "icon": "🪷", "cost": 6, "desc": "Cultural lotus badge for bilingual stars."},
    {"id": "sticker_rocket", "name": "Turbo Rocket", "category": "sticker", "icon": "🚀", "cost": 8, "desc": "Blast off to higher reading levels!"},
    {"id": "theme_sunshine", "name": "Sunshine Sky", "category": "theme", "icon": "☀️", "cost": 0, "desc": "Default cheerful sky-blue & yellow theme."},
    {"id": "theme_starlight", "name": "Starry Night", "category": "theme", "icon": "🌙", "cost": 12, "desc": "Calm twilight purple & gold buddy frame."},
    {"id": "theme_forest", "name": "Emerald Forest", "category": "theme", "icon": "🌿", "cost": 12, "desc": "Fresh nature green buddy backdrop."},
]

# ============================================================================
# SIX-STAGE PROGRESSIVE LEARNING ROADMAP
# ============================================================================

SIX_STAGE_ROADMAP: List[Dict[str, Any]] = [
    {"stage": 1, "title": "Alphabet Recognition", "te": "అక్షర గుర్తింపు", "icon": "🅰️", "screen": "akshara_phonics_lab", "desc": "Master Achulu, Hallulu & English A–Z"},
    {"stage": 2, "title": "Sounds & Phonics", "te": "శబ్ద & ఫోనిక్స్", "icon": "🔊", "screen": "akshara_phonics_lab", "desc": "Mahaprana pairs, blending & tracing"},
    {"stage": 3, "title": "Letters & Word Formation", "te": "పద నిర్మాణం", "icon": "🧱", "screen": "learning_games", "desc": "Guninthalu, Ottulu & Word Building"},
    {"stage": 4, "title": "Vocabulary & Sentences", "te": "పదజాలం & వాక్యాలు", "icon": "📝", "screen": "learning_games", "desc": "Grammar, Riddles & Sentence Order"},
    {"stage": 5, "title": "Reading Passages & Stories", "te": "కథలు & పఠనం", "icon": "📚", "screen": "stories_world", "desc": "Multi-page Picture Books & Narration"},
    {"stage": 6, "title": "Comprehension & Fluency", "te": "అవగాహన & వేగం", "icon": "🎙️", "screen": "reading_assessment", "desc": "AI Reading Assessment & Certificates"},
]
