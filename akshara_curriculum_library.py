"""
Engine 1: AksharaMitra Curriculum & Content Intelligence Library
================================================================
Structured, expandable 14-class x 2-language x 5-difficulty learning library
grounded in verified official board stages (NCERT, CBSE NCF-FS/NCF-SE,
SCERT Telangana, Cambridge International) with strict provenance tracking.
"""
from __future__ import annotations

import json
from typing import Any, Dict, List, Optional

from auth_guard import get_db_connection as get_connection, init_auth_tables

ALL_CLASS_LEVELS: List[str] = [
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

DIFFICULTY_TIERS: List[str] = [
    "Beginner",
    "Developing",
    "Intermediate",
    "Advanced",
    "Challenge",
]

SUPPORTED_BOARDS: List[str] = [
    "NCERT",
    "CBSE",
    "SCERT Telangana",
    "Cambridge International",
]

SUPPORTED_LANGUAGES: List[str] = ["Telugu", "English"]

OFFICIAL_CURRICULUM_SOURCES: List[Dict[str, str]] = [
    {
        "source_id": "SRC-NCERT-EL-2025",
        "country": "India",
        "board": "NCERT",
        "curriculum_name": "NCERT Learning Outcomes (Elementary Stage, Classes 1-8)",
        "academic_year": "2025-26",
        "title": "Learning Outcomes at the Elementary Stage",
        "url": "https://ncert.nic.in/",
        "license_note": "Official syllabus competencies referenced; passages & exercises are original supplemental creations.",
        "verification_status": "verified_curriculum_topic",
    },
    {
        "source_id": "SRC-CBSE-NCF-2025",
        "country": "India",
        "board": "CBSE",
        "curriculum_name": "CBSE NCF-FS & NCF-SE 5+3+3+4 Curriculum",
        "academic_year": "2025-26",
        "title": "CBSE Academic Curriculum & Foundational/Preparatory/Middle/Secondary Frameworks",
        "url": "https://cbseacademic.nic.in/",
        "license_note": "Official curricular structure referenced; practice content is original.",
        "verification_status": "verified_curriculum_topic",
    },
    {
        "source_id": "SRC-SCERT-TS-2025",
        "country": "India",
        "board": "SCERT Telangana",
        "curriculum_name": "SCERT Telangana Telugu & English Syllabus (Classes 1-10)",
        "academic_year": "2025-26",
        "title": "SCERT Telangana State Board eTextBooks & Competencies",
        "url": "https://scert.telangana.gov.in/",
        "license_note": "Official state syllabus topics referenced; exercises are original supplemental creations.",
        "verification_status": "verified_curriculum_topic",
    },
    {
        "source_id": "SRC-CAMBRIDGE-2025",
        "country": "International",
        "board": "Cambridge International",
        "curriculum_name": "Cambridge Primary (Stages 1-6) & Lower Secondary English (0861, Stages 7-9)",
        "academic_year": "2025-26",
        "title": "Cambridge Primary & Lower Secondary Curriculum Frameworks",
        "url": "https://www.cambridgeinternational.org/",
        "license_note": "Framework strand structure referenced; content is original supplemental practice.",
        "verification_status": "verified_curriculum_topic",
    },
]

# Class-wise pedagogical profiles (distinct per class — never static clones)
CLASS_CURRICULUM_MATRIX: Dict[str, Dict[str, Any]] = {
    "Pre-Primary": {
        "stage": "Foundational (NCF-FS)",
        "board": "CBSE",
        "source_id": "SRC-CBSE-NCF-2025",
        "English": {
            "phonics_focus": "Environmental sounds, listening rhythm, uppercase A-M shape recognition",
            "learning_outcome": "Recognize familiar sounds and match letters to everyday objects.",
            "vocab": [
                ("Sun", "The bright star in our sky", "/sʌn/", "Sun", "CVC", "The sun shines bright.", ["sky", "day"], "Nature", "Beginner"),
                ("Ball", "A round toy we roll and bounce", "/bɔːl/", "Ball", "double-l", "Roll the red ball.", ["toy", "play"], "Everyday", "Beginner"),
            ],
            "passage_title": "Bright Morning Sky",
            "passage": "Look up! A big yellow sun smiles in the blue sky. Birds sing tweet-tweet.",
            "question": ("What is bright and yellow in the sky?", ["The sun", "A shoe", "A chair", "A bus"], "The sun", "direct"),
        },
        "Telugu": {
            "phonics_focus": "శబ్ద అవగాహన, పాటలు, అ-ఈ అక్షర ఆకార గుర్తింపు",
            "learning_outcome": "చిత్రాలను చూసి తెలుగు అక్షరాలను, శబ్దాలను గుర్తించడం.",
            "vocab": [
                ("అమ్మ", "Mother (మాతృమూర్తి)", "am-ma", "అ + మ్మ", "ద్విత్వాక్షరం", "అమ్మ నవ్వు చాలా బాగుంది.", ["నాన్న", "ఇల్లు"], "Family", "Beginner"),
                ("ఆట", "Play / Game", "aa-ta", "ఆ + ట", "దీర్ఘాచ్చు", "పిల్లలు బంతితో ఆట ఆడారు.", ["బంతి", "పాట"], "Everyday", "Beginner"),
            ],
            "passage_title": "ఉదయపు ఆనందం",
            "passage": "అమ్మ పిలిచింది. చిన్నారి లేచింది. బయట ఆకాశంలో సూర్యుడు మెరిశాడు.",
            "question": ("చిన్నారిని ఎవరు పిలిచారు?", ["అమ్మ", "రైలు", "పడవ", "బల్ల"], "అమ్మ", "direct"),
        },
    },
    "Nursery": {
        "stage": "Foundational (NCF-FS)",
        "board": "CBSE",
        "source_id": "SRC-CBSE-NCF-2025",
        "English": {
            "phonics_focus": "Uppercase A-Z letter-sound pairing (/æ/ apple, /b/ bat, /k/ cat)",
            "learning_outcome": "Connect beginning letter sounds to familiar pictured words.",
            "vocab": [
                ("Apple", "A sweet red or green fruit", "/ˈæp.əl/", "Ap-ple", "double-p", "An apple a day keeps us healthy.", ["fruit", "red"], "Food", "Beginner"),
                ("Moon", "The bright light in the night sky", "/muːn/", "Moon", "oo vowel team", "We see the moon at night.", ["star", "night"], "Space", "Beginner"),
            ],
            "passage_title": "Little Red Apple",
            "passage": "A is for apple. B is for ball. Little Sam likes to bounce his red ball.",
            "question": ("What does Sam like to bounce?", ["His red ball", "A table", "A tree", "A cloud"], "His red ball", "direct"),
        },
        "Telugu": {
            "phonics_focus": "అచ్చులు (అ నుండి అః), 2-అక్షరాల పరిచిత పదాలు",
            "learning_outcome": "అచ్చులను స్పష్టంగా పలకడం మరియు చిన్న పదాలను గుర్తించడం.",
            "vocab": [
                ("ఆవు", "Cow", "aa-vu", "ఆ + వు", "అచ్చు-హల్లు", "ఆవు పచ్చని గడ్డి తింటుంది.", ["పాలు", "గడ్డి"], "Animals", "Beginner"),
                ("ఇల్లు", "House / Home", "il-lu", "ఇ + ల్లు", "ద్విత్వాక్షరం", "మా ఇల్లు చాలా శుభ్రంగా ఉంది.", ["గది", "తోట"], "Everyday", "Beginner"),
            ],
            "passage_title": "మా చిన్న తోట",
            "passage": "ఇది మా ఇల్లు. ఇంటి ముందు ఆవు ఉంది. తోటలో పూలు విరిశాయి.",
            "question": ("ఇంటి ముందు ఏమి ఉంది?", ["ఆవు", "విమానం", "సముద్రం", "కొండ"], "ఆవు", "direct"),
        },
    },
    "LKG": {
        "stage": "Foundational (NCF-FS)",
        "board": "CBSE",
        "source_id": "SRC-CBSE-NCF-2025",
        "English": {
            "phonics_focus": "Lowercase letters a-z, short vowel CVC blending (cat, pen, sun)",
            "learning_outcome": "Blend three single sounds to read simple CVC words.",
            "vocab": [
                ("Star", "A glowing point of light in space", "/stɑːr/", "Star", "st-blend", "One bright star twinkles above.", ["sky", "glow"], "Space", "Beginner"),
                ("Nest", "A cozy home built by birds", "/nest/", "Nest", "final -st", "Three eggs rest inside the nest.", ["bird", "tree"], "Nature", "Developing"),
            ],
            "passage_title": "The Cozy Nest",
            "passage": "A blue bird sits in a tree. She builds a soft nest with twigs. Two tiny chicks peep happily.",
            "question": ("Where does the blue bird build a nest?", ["In a tree", "Under a bus", "In a shoe", "On a boat"], "In a tree", "direct"),
        },
        "Telugu": {
            "phonics_focus": "అచ్చులు + క-న హల్లులు, సరళ శబ్ద కలయిక",
            "learning_outcome": "సరళ పదాలను అక్షరం-అక్షరం కలిపి చదవడం.",
            "vocab": [
                ("కల", "Dream / Aspiration", "ka-la", "క + ల", "సరళ పదాలు", "పాప ఒక అందమైన కల కన్నది.", ["నిద్ర", "ఆశ"], "Everyday", "Beginner"),
                ("పలక", "Writing slate", "pa-la-ka", "ప + ల + క", "సరళ పదాలు", "రాము పలక మీద అక్షరాలు రాశాడు.", ["బలపం", "పుస్తకం"], "School", "Developing"),
            ],
            "passage_title": "పాఠశాల ఆట",
            "passage": "కమల పలక తెచ్చింది. రవి బలపం ఇచ్చాడు. ఇద్దరూ కలిసి చక్కగా రాశారు.",
            "question": ("కమల ఏమి తెచ్చింది?", ["పలక", "బంతి", "కారు", "గడియారం"], "పలక", "direct"),
        },
    },
    "UKG": {
        "stage": "Foundational (NCF-FS)",
        "board": "CBSE",
        "source_id": "SRC-CBSE-NCF-2025",
        "English": {
            "phonics_focus": "CVC words, sight words (the, and, look, play), short 3-sentence stories",
            "learning_outcome": "Recognize sight words automatically and read short sentences.",
            "vocab": [
                ("Planet", "A large world moving around a star", "/ˈplæn.ɪt/", "Plan-et", "pl-blend", "Earth is our green and blue planet.", ["earth", "orbit"], "Science", "Developing"),
                ("Garden", "Land where flowers and plants grow", "/ˈɡɑːr.dən/", "Gar-den", "r-controlled", "Yellow butterflies visit our garden.", ["flower", "leaf"], "Nature", "Beginner"),
            ],
            "passage_title": "Butterflies in the Garden",
            "passage": "Look at the pretty garden! Red roses and yellow marigolds bloom in the sun. Two colorful butterflies dance from flower to flower.",
            "question": ("What dances from flower to flower?", ["Two colorful butterflies", "Two big trucks", "Three frogs", "Five kites"], "Two colorful butterflies", "direct"),
        },
        "Telugu": {
            "phonics_focus": "పూర్తి హల్లులు, సులభ గుణింతాలు (ా, ి, ు)",
            "learning_outcome": "చిన్న వాక్యాలను విరామ చిహ్నాలతో చదవడం.",
            "vocab": [
                ("చందమామ", "The Moon", "chan-da-maa-ma", "చం + ద + మా + మ", "అనుస్వారం", "రాత్రి ఆకాశంలో చందమామ వెలుగుతుంది.", ["చుక్కలు", "రాత్రి"], "Space", "Developing"),
                ("చిలుక", "Parrot", "chi-lu-ka", "చి + లు + క", "గుణింతం (ి, ు)", "పచ్చని చిలుక తియ్యని పండు తిన్నది.", ["పక్షి", "చెట్టు"], "Animals", "Beginner"),
            ],
            "passage_title": "పచ్చని చిలుక",
            "passage": "మా ఇంటి జామ చెట్టుపై ఒక పచ్చని చిలుక వాలింది. అది కమ్మని జామకాయ తిన్నది. మళ్ళీ ఆకాశంలోకి ఎగిరింది.",
            "question": ("చిలుక ఏ చెట్టుపై వాలింది?", ["జామ చెట్టు", "కొబ్బరి చెట్టు", "వేప చెట్టు", "తాటి చెట్టు"], "జామ చెట్టు", "direct"),
        },
    },
    "Class 1": {
        "stage": "Foundational (NCERT/SCERT)",
        "board": "NCERT",
        "source_id": "SRC-NCERT-EL-2025",
        "English": {
            "phonics_focus": "Consonant blends (bl, st, tr), digraphs (sh, ch, th), short & long vowels",
            "learning_outcome": "Decode words with common digraphs and read 40-60 word passages.",
            "vocab": [
                ("Shine", "To give out bright light", "/ʃaɪn/", "Shine", "sh-digraph + silent-e", "Stars shine in the dark sky.", ["glow", "bright"], "Science", "Beginner"),
                ("Orbit", "The curved path around the Sun", "/ˈɔːr.bɪt/", "Or-bit", "r-controlled", "Planets travel in a neat orbit.", ["circle", "planet"], "Space", "Developing"),
            ],
            "passage_title": "Solar System — Our Sun and Earth",
            "passage": "Look up at the bright sky! Our Sun is a big, warm star. Eight planets move around the Sun. Earth is our green and blue home. The Moon travels around Earth every night.",
            "question": ("How many planets move around our Sun?", ["Eight planets", "Two planets", "One planet", "Twelve planets"], "Eight planets", "direct"),
        },
        "Telugu": {
            "phonics_focus": "పూర్తి గుణింతాలు మరియు ద్విత్వాక్షరాలు (క్క, మ్మ, త్త)",
            "learning_outcome": "గుణింతాలు, ద్విత్వాక్షరాలతో కూడిన చిన్న పేరాగ్రాఫ్‌లు చదవడం.",
            "vocab": [
                ("సూర్యుడు", "The Sun", "soor-yu-du", "సూ + ర్యు + డు", "య-ఒత్తు", "సూర్యుడు మనకు వెలుగు, వేడి ఇస్తాడు.", ["వెలుగు", "భూమి"], "Space", "Developing"),
                ("భూమి", "Planet Earth", "bhoo-mi", "భూ + మి", "దీర్ఘాక్షరం", "మనమందరం భూమిపై నివసిస్తున్నాము.", ["నీరు", "చెట్లు"], "Space", "Beginner"),
            ],
            "passage_title": "సౌర కుటుంబం — మన సూర్యుడు",
            "passage": "ఆకాశంలో సూర్యుడు ఒక పెద్ద నక్షత్రం. సూర్యుడు మనకు వెలుగును, వేడిని ఇస్తాడు. భూమి సూర్యుని చుట్టూ తిరుగుతుంది. మనమందరం భూమిపై ఆనందంగా ఉంటాము.",
            "question": ("భూమి దేని చుట్టూ తిరుగుతుంది?", ["సూర్యుని చుట్టూ", "మేఘాల చుట్టూ", "కొండల చుట్టూ", "సముద్రం చుట్టూ"], "సూర్యుని చుట్టూ", "direct"),
        },
    },
    "Class 2": {
        "stage": "Foundational (NCERT/SCERT)",
        "board": "NCERT",
        "source_id": "SRC-NCERT-EL-2025",
        "English": {
            "phonics_focus": "Vowel teams (ai, ee, oa), silent letters, 2-syllable words",
            "learning_outcome": "Read multi-sentence stories smoothly and identify sequence of events.",
            "vocab": [
                ("Seedling", "A young plant growing from a seed", "/ˈsiːd.lɪŋ/", "Seed-ling", "ee vowel team", "Water helps the tiny seedling grow.", ["sprout", "plant"], "Nature", "Developing"),
                ("Protect", "To keep safe from harm", "/prəˈtekt/", "Pro-tect", "pr-blend", "Clean air and trees protect our Earth.", ["guard", "save"], "Environment", "Intermediate"),
            ],
            "passage_title": "Maya's Rainwater Seed",
            "passage": "Maya planted a mango seed in a small clay pot. Every morning, she poured a cup of rainwater on the soil. Soon, two bright green leaves popped out to greet the warm sun.",
            "question": ("What popped out of the soil after Maya watered the seed?", ["Two bright green leaves", "A yellow kite", "A wooden bridge", "A silver bell"], "Two bright green leaves", "sequence"),
        },
        "Telugu": {
            "phonics_focus": "సంయుక్తాక్షరాలు (స్త, ప్ర, క్ష) మరియు వచనాలు",
            "learning_outcome": "సంయుక్తాక్షర పదాలను స్పష్టంగా పలికి కథ క్రమాన్ని చెప్పడం.",
            "vocab": [
                ("పుస్తకం", "Book", "pus-ta-kam", "పు + స్త + కం", "స-త సంయుక్తాక్షరం", "మంచి పుస్తకం మంచి మిత్రుడు లాంటిది.", ["చదువు", "జ్ఞానం"], "Education", "Developing"),
                ("వర్షం", "Rain", "var-sham", "వ + ర్షం", "ర-ష సంయుక్తాక్షరం", "వానాకాలంలో వర్షం చెరువులను నింపుతుంది.", ["మేఘాలు", "నీరు"], "Nature", "Beginner"),
            ],
            "passage_title": "మాయ మొక్క",
            "passage": "మాయ తన పెరట్లో ఒక చిన్న మామిడి విత్తనం నాటింది. ప్రతి రోజూ ఉదయం దానికి వర్షపు నీరు పోసింది. కొద్ది రోజుల్లోనే పచ్చని చిగురు ఆకులు బయటకు వచ్చాయి.",
            "question": ("మాయ ఏ విత్తనం నాటింది?", ["మామిడి విత్తనం", "కొబ్బరి కాయ", "బంతి పూలు", "మర్రి విత్తనం"], "మామిడి విత్తనం", "direct"),
        },
    },
    "Class 3": {
        "stage": "Preparatory (CBSE NCF-SE / Santoor)",
        "board": "CBSE",
        "source_id": "SRC-CBSE-NCF-2025",
        "English": {
            "phonics_focus": "Prefixes (un-, re-), suffixes (-ful, -less), multisyllabic decoding",
            "learning_outcome": "Identify main ideas and use context clues to learn new words.",
            "vocab": [
                ("Mercury", "The smallest and closest planet to the Sun", "/ˈmɜːr.kjə.ri/", "Mer-cu-ry", "3-syllable proper noun", "Mercury completes one orbit faster than Earth.", ["planet", "inner"], "Space", "Intermediate"),
                ("Gravity", "The invisible force that pulls objects together", "/ˈɡræv.ə.ti/", "Grav-i-ty", "-ity suffix", "Gravity keeps planets orbiting the Sun.", ["force", "pull"], "Science", "Intermediate"),
            ],
            "passage_title": "Solar System — Eight Worlds Around Our Star",
            "passage": "At the center of our Solar System shines the Sun, a giant ball of hot glowing gas. Eight planets circle it along invisible paths called orbits. Close to the Sun are rocky planets like Mercury, Venus, Earth, and Mars. Farther away spin giant planets made of gas and ice.",
            "question": ("What are the invisible paths planets follow around the Sun called?", ["Orbits", "Comets", "Telescopes", "Craters"], "Orbits", "meaning"),
        },
        "Telugu": {
            "phonics_focus": "బహుళాక్షర పదాలు, సామెతలు మరియు ప్రధాన భావం",
            "learning_outcome": "పేరాలోని ప్రధాన విషయాన్ని మరియు కొత్త పదాల అర్థాన్ని గ్రహించడం.",
            "vocab": [
                ("గ్రహాలు", "Planets", "gra-haa-lu", "గ్ర + హా + లు", "గ-ర ఒత్తు", "సౌర కుటుంబంలో ఎనిమిది ప్రధాన గ్రహాలు ఉన్నాయి.", ["సూర్యుడు", "కక్ష్య"], "Space", "Intermediate"),
                ("కక్ష్య", "Orbit / Path", "kak-shya", "క + క్ష్య", "క్ష సంయుక్తాక్షరం", "ప్రతి గ్రహం తన కక్ష్యలో తిరుగుతుంది.", ["తిరగడం", "మార్గం"], "Space", "Intermediate"),
            ],
            "passage_title": "సౌర కుటుంబం — ఎనిమిది గ్రహాల ప్రయాణం",
            "passage": "సౌర కుటుంబం మధ్యలో ప్రకాశవంతమైన సూర్యుడు ఉంటాడు. బుధుడు, శుక్రుడు, భూమి, అంగారకుడు వంటి రాతి గ్రహాలు సూర్యునికి దగ్గరగా ఉంటాయి. దూరంగా ఉన్న బృహస్పతి, శని పెద్ద వాయు గ్రహాలు. ప్రతి గ్రహం తన నిర్ణీత కక్ష్యలో తిరుగుతుంది.",
            "question": ("సూర్యునికి దగ్గరగా ఉన్న గ్రహాల స్వభావం ఏమిటి?", ["రాతి గ్రహాలు", "మంచు మేఘాలు మాత్రమే", "పక్షుల గూళ్ళు", "సముద్రపు అలలు"], "రాతి గ్రహాలు", "main_idea"),
        },
    },
    "Class 4": {
        "stage": "Preparatory (SCERT/NCERT)",
        "board": "SCERT Telangana",
        "source_id": "SRC-SCERT-TS-2025",
        "English": {
            "phonics_focus": "Root words, irregular plurals, vowel-team patterns (-ough, -tion)",
            "learning_outcome": "Read informational passages fluently and infer cause-and-effect.",
            "vocab": [
                ("Evaporation", "Liquid turning into vapor due to heat", "/ɪˌvæp.əˈreɪ.ʃən/", "E-vap-o-ra-tion", "-tion suffix", "Sunlight causes evaporation from rivers and lakes.", ["vapor", "heat"], "Science", "Intermediate"),
                ("Condensation", "Water vapor cooling into tiny droplets", "/ˌkɒn.denˈseɪ.ʃən/", "Con-den-sa-tion", "-tion suffix", "Condensation forms fluffy clouds high in the sky.", ["clouds", "rain"], "Science", "Advanced"),
            ],
            "passage_title": "The Endless Water Cycle",
            "passage": "Every drop of rain has traveled far before touching the earth. Warm sunlight heats oceans and rivers, lifting invisible vapor through evaporation. High in the cool air, condensation gathers droplets into clouds until rain falls back to nourish forests and farms.",
            "question": ("Why does invisible water vapor turn back into clouds high in the sky?", ["Because cool air causes condensation", "Because rivers freeze underground", "Because wind stops blowing", "Because trees drink clouds"], "Because cool air causes condensation", "inference"),
        },
        "Telugu": {
            "phonics_focus": "సరళ సంధులు, విభక్తులు, పర్యావరణ కథనాలు",
            "learning_outcome": "విషయ ప్రధానమైన పాఠాలను చదివి కారణం-ఫలితం విశ్లేషించడం.",
            "vocab": [
                ("బాష్పీభవనం", "Evaporation", "baash-pee-bha-va-nam", "బా + ష్పీ + భ + వ + నం", "ష-ప ఒత్తు", "ఎండ వేడిమికి సముద్రపు నీరు బాష్పీభవనం చెందుతుంది.", ["ఆవిరి", "మేఘం"], "Science", "Intermediate"),
                ("సంరక్షణ", "Conservation / Protection", "sam-rak-sha-na", "సం + ర + క్ష + ణ", "క్ష సంయుక్తాక్షరం", "జల సంరక్షణ మన అందరి బాధ్యత.", ["నీరు", "పొదుపు"], "Environment", "Intermediate"),
            ],
            "passage_title": "అంతం లేని జలచక్రం",
            "passage": "సూర్యుని వేడి వల్ల నదులు, సముద్రాలలోని నీరు ఆవిరిగా మారి ఆకాశానికి చేరుతుంది. పైకి వెళ్ళిన నీటి ఆవిరి చల్లబడి మేఘాలుగా మారుతుంది. మేఘాలు వర్షంగా కురిసి మళ్ళీ భూమిని పచ్చగా మారుస్తాయి.",
            "question": ("మేఘాలు ఎలా ఏర్పడతాయి?", ["నీటి ఆవిరి చల్లబడటం వల్ల", "చెట్లు పెరగడం వల్ల", "కొండలు కదలడం వల్ల", "గాలి ఆగడం వల్ల"], "నీటి ఆవిరి చల్లబడటం వల్ల", "inference"),
        },
    },
    "Class 5": {
        "stage": "Preparatory (NCERT/SCERT)",
        "board": "NCERT",
        "source_id": "SRC-NCERT-EL-2025",
        "English": {
            "phonics_focus": "Greek & Latin roots (astro-, geo-, tele-), multi-clause phrasing",
            "learning_outcome": "Analyze multi-paragraph science passages and draw supported inferences.",
            "vocab": [
                ("Rotation", "Spinning of a planet on its own axis", "/rəʊˈteɪ.ʃən/", "Ro-ta-tion", "-ation noun", "Earth's 24-hour rotation gives us day and night.", ["axis", "day-night"], "Space", "Intermediate"),
                ("Revolution", "One complete orbit around the Sun", "/ˌrev.əˈluː.ʃən/", "Rev-o-lu-tion", "-ution pattern", "Earth takes 365 days for one revolution around the Sun.", ["orbit", "seasons"], "Space", "Advanced"),
            ],
            "passage_title": "Solar System — Rotation, Revolution, and Seasons",
            "passage": "Why do we have day, night, and changing seasons? While Earth spins smoothly on its tilted axis in a 24-hour rotation, the side facing the Sun enjoys daylight. Meanwhile, Earth completes one full revolution around the Sun every 365 days, bringing summer, monsoon, and winter across the globe.",
            "question": ("What causes day and night on Earth?", ["Earth spinning on its own axis (rotation)", "The Moon hiding behind Mars", "Clouds blocking all stars", "Oceans changing temperature"], "Earth spinning on its own axis (rotation)", "inference"),
        },
        "Telugu": {
            "phonics_focus": "సవర్ణదీర్ఘ సంధి, గుణ సంధి, శాస్త్రీయ విజ్ఞాన వ్యాసాలు",
            "learning_outcome": "శాస్త్రీయ పదజాలాన్ని సరైన ఉచ్చారణతో చదివి తార్కిక ప్రశ్నలకు జవాబు ఇవ్వడం.",
            "vocab": [
                ("భ్రమణం", "Rotation on axis", "bhra-ma-nam", "భ్ర + మ + ణం", "భ-ర ఒత్తు", "భూమి తన అక్షం చుట్టూ తిరగడాన్ని భ్రమణం అంటారు.", ["పగలు", "రాత్రి"], "Space", "Intermediate"),
                ("పరిభ్రమణం", "Revolution around Sun", "pa-ri-bhra-ma-nam", "ప + రి + భ్ర + మ + ణం", "సంయుక్తాక్షరం", "భూమి సూర్యుని చుట్టూ పరిభ్రమణం చేయడానికి 365 రోజులు పడుతుంది.", ["ఋతువులు", "సంవత్సరం"], "Space", "Advanced"),
            ],
            "passage_title": "సౌర కుటుంబం — భూమి భ్రమణం మరియు ఋతువులు",
            "passage": "భూమి తన అక్షం చుట్టూ 24 గంటలలో ఒకసారి తిరుగుతుంది; దీనినే భ్రమణం అంటారు. దీని వల్లే పగలు, రాత్రి ఏర్పడతాయి. భూమి వాలు అక్షంతో సూర్యుని చుట్టూ 365 రోజులలో ఒక పరిభ్రమణం పూర్తి చేయడం వల్ల వేసవి, వర్షాకాలం, శీతాకాలం మారుతుంటాయి.",
            "question": ("పగలు మరియు రాత్రి ఏర్పడటానికి ప్రధాన కారణం ఏమిటి?", ["భూమి తన అక్షం చుట్టూ భ్రమణం చేయడం", "చంద్రుడు వెలుతురు ఇవ్వకపోవడం", "సముద్రాలు ఎండిపోవడం", "నక్షత్రాలు రాలడం"], "భూమి తన అక్షం చుట్టూ భ్రమణం చేయడం", "inference"),
        },
    },
    "Class 6": {
        "stage": "Middle (NCF-SE / Cambridge Stage 6)",
        "board": "Cambridge International",
        "source_id": "SRC-CAMBRIDGE-2025",
        "English": {
            "phonics_focus": "Academic prefixes (inter-, trans-, micro-), contextual synonyms",
            "learning_outcome": "Evaluate author purpose and interpret subject-specific vocabulary.",
            "vocab": [
                ("Biodiversity", "The rich variety of living species in a habitat", "/ˌbaɪ.əʊ.daɪˈvɜː.sə.ti/", "Bi-o-di-ver-si-ty", "bio- + diversity", "Wetlands protect remarkable bird and fish biodiversity.", ["ecosystem", "species"], "Biology", "Intermediate"),
                ("Photosynthesis", "Process by which green plants make food using sunlight", "/ˌfəʊ.təʊˈsɪn.θə.sɪs/", "Pho-to-syn-the-sis", "ph- / th- digraphs", "Leaves perform photosynthesis to release oxygen.", ["chlorophyll", "sunlight"], "Biology", "Advanced"),
            ],
            "passage_title": "Forests as Earth's Green Lungs",
            "passage": "Healthy forests sustain complex biodiversity from soil microbes to canopy eagles. Through photosynthesis, leaves absorb carbon dioxide and release fresh oxygen, stabilizing regional rainfall and preventing fertile topsoil from washing away during monsoon storms.",
            "question": ("How do forests help protect topsoil during monsoon storms?", ["Tree roots and canopy cover slow erosion", "Trees turn into rivers", "Leaves stop sunlight completely", "Soil flies into space"], "Tree roots and canopy cover slow erosion", "inference"),
        },
        "Telugu": {
            "phonics_focus": "సమాసాలు (ద్వంద్వ, తత్పురుష), పర్యావరణ మరియు చరిత్ర పాఠ్యాంశాలు",
            "learning_outcome": "విషయ సంబంధిత పదాలను ఖచ్చితంగా చదివి భావాన్ని విశ్లేషించడం.",
            "vocab": [
                ("జీవవైవిధ్యం", "Biodiversity", "jee-va-vai-vidh-yam", "జీ + వ + వై + వి + ధ్యం", "ధ-య ఒత్తు", "అడవులు అపారమైన జీవవైవిధ్యానికి నిలయాలు.", ["పర్యావరణం", "ప్రాణులు"], "Biology", "Intermediate"),
                ("కిరణజన్య సంయోగక్రియ", "Photosynthesis", "ki-ra-na-jan-ya...", "కి + ర + ణ + జ + న్య", "న-య ఒత్తు", "మొక్కలు సూర్యరశ్మి సహాయంతో ఆహారాన్ని తయారు చేస్తాయి.", ["ఆక్సిజన్", "ఆకులు"], "Biology", "Advanced"),
            ],
            "passage_title": "భూమికి ఊపిరితిత్తులు — అడవులు",
            "passage": "దట్టమైన అడవులు అద్భుతమైన జీవవైవిధ్యాన్ని కాపాడతాయి. చెట్లు కిరణజన్య సంయోగక్రియ ద్వారా కార్బన్ డయాక్సైడ్‌ను గ్రహించి స్వచ్ఛమైన ఆక్సిజన్‌ను విడుదల చేస్తాయి. అందుకే అడవులను భూమి ఊపిరితిత్తులుగా పిలుస్తారు.",
            "question": ("అడవులను భూమి ఊపిరితిత్తులు అని ఎందుకు అంటారు?", ["ఆక్సిజన్‌ను విడుదల చేసి గాలిని శుభ్రపరుస్తాయి కాబట్టి", "అవి రాళ్ళతో నిండి ఉంటాయి కాబట్టి", "అవి వర్షాన్ని ఆపుతాయి కాబట్టి", "అక్కడ నీరు ఉండదు కాబట్టి"], "ఆక్సిజన్‌ను విడుదల చేసి గాలిని శుభ్రపరుస్తాయి కాబట్టి", "main_idea"),
        },
    },
    "Class 7": {
        "stage": "Middle (NCERT/SCERT / Cambridge Stage 7)",
        "board": "SCERT Telangana",
        "source_id": "SRC-SCERT-TS-2025",
        "English": {
            "phonics_focus": "Complex suffix stress shifts (-tion/-sion/-cial), figurative idioms",
            "learning_outcome": "Interpret complex clauses and distinguish literal vs figurative meaning.",
            "vocab": [
                ("Architecture", "Art and science of designing durable structures", "/ˈɑːr.kɪ.tek.tʃər/", "Ar-chi-tec-ture", "ch=/k/ + -ture", "Kakatiya temple architecture showcases exquisite stone carving.", ["heritage", "engineering"], "History", "Intermediate"),
                ("Irrigation", "Supplying water through canals to farmland", "/ˌɪr.ɪˈɡeɪ.ʃən/", "Ir-ri-ga-tion", "double-r + -tion", "Ancient interconnected lakes enabled sustainable irrigation.", ["reservoir", "canal"], "History", "Advanced"),
            ],
            "passage_title": "Engineering Marvels of Kakatiya Lakes",
            "passage": "Centuries ago, Kakatiya rulers built chain-linked tanks across Telangana so overflow from higher reservoirs naturally filled lower lakes. This thoughtful irrigation architecture turned dry plains into thriving rice fields while teaching communities shared water stewardship.",
            "question": ("What made the Kakatiya chain-tank design sustainable?", ["Overflow from upper lakes automatically filled lower reservoirs", "Water was imported by ships", "Lakes were built only on mountain peaks", "Rainwater was pumped into deserts"], "Overflow from upper lakes automatically filled lower reservoirs", "inference"),
        },
        "Telugu": {
            "phonics_focus": "సంధులు-సమాసాల అన్వయం, చారిత్రక మరియు సాంకేతిక వ్యాసాలు",
            "learning_outcome": "సంక్లిష్ట వాక్య నిర్మాణాన్ని అనర్గళంగా చదివి అంతరార్థాన్ని గ్రహించడం.",
            "vocab": [
                ("నిర్మాణశైలి", "Architectural style", "nir-maa-na-shai-li", "ని + ర్మా + ణ + శై + లి", "ర-మ ఒత్తు", "రామప్ప దేవాలయ నిర్మాణశైలి ప్రపంచ ప్రసిద్ధి పొందింది.", ["శిల్పకళ", "చరిత్ర"], "History", "Intermediate"),
                ("నీటిపారుదల", "Irrigation system", "nee-ti-paa-ru-da-la", "నీ + టి + పా + రు + ద + ల", "తెలుగు సమాసం", "చెరువుల గొలుసుకట్టు నీటిపారుదల వ్యవస్థ రైతులకు వరం.", ["చెరువు", "వ్యవసాయం"], "History", "Intermediate"),
            ],
            "passage_title": "కాకతీయుల గొలుసుకట్టు చెరువుల విజ్ఞానం",
            "passage": "శతాబ్దాల క్రితమే కాకతీయ పాలకులు తెలంగాణలో గొలుసుకట్టు చెరువుల వ్యవస్థను నిర్మించారు. పై చెరువు నిండినప్పుడు మత్తడి ద్వారా నీరు దిగువ చెరువులోకి ప్రవహించేలా తీర్చిదిద్దిన ఈ నీటిపారుదల నిర్మాణశైలి నేటికీ ఆదర్శప్రాయం.",
            "question": ("గొలుసుకట్టు చెరువుల ప్రధాన ప్రత్యేకత ఏమిటి?", ["పై చెరువు నీరు సహజంగా దిగువ చెరువులోకి ప్రవహించడం", "చెరువులను ఇసుకతో నింపడం", "వర్షపు నీటిని ఆపడం", "నీటిని సముద్రంలో కలపడం"], "పై చెరువు నీరు సహజంగా దిగువ చెరువులోకి ప్రవహించడం", "inference"),
        },
    },
    "Class 8": {
        "stage": "Middle (NCERT/CBSE / Cambridge Stage 8)",
        "board": "NCERT",
        "source_id": "SRC-NCERT-EL-2025",
        "English": {
            "phonics_focus": "Technical Latin/Greek vocabulary, commonly confused pairs (elliptical/ecliptic)",
            "learning_outcome": "Evaluate evidence-based scientific explanations and complex technical terms.",
            "vocab": [
                ("Gravitational", "Relating to the attractive force between masses", "/ˌɡræv.ɪˈteɪ.ʃən.əl/", "Grav-i-ta-tion-al", "-ational suffix", "Solar gravitational pull maintains elliptical planetary orbits.", ["inertia", "mass"], "Astrophysics", "Advanced"),
                ("Elliptical", "Having an elongated oval orbital shape", "/ɪˈlɪp.tɪ.kəl/", "El-lip-ti-cal", "double-l + -ical", "Kepler proved that planets follow elliptical rather than circular paths.", ["oval", "eccentricity"], "Astrophysics", "Challenge"),
            ],
            "passage_title": "Solar System — Gravitational Mechanics and Planetary Classification",
            "passage": "Our Solar System is governed by a delicate balance between solar gravitational attraction and planetary inertia, keeping worlds in stable elliptical orbits. Terrestrial inner planets—Mercury, Venus, Earth, and Mars—possess dense silicate crusts, whereas gas giants like Jupiter and Saturn hold deep hydrogen-helium atmospheres, separated by the rocky Asteroid Belt.",
            "question": ("Which two physical forces keep planets in stable elliptical orbits?", ["Solar gravitational attraction and planetary inertia", "Ocean tides and atmospheric winds", "Volcanic heat and tectonic plates", "Lunar eclipses and comets"], "Solar gravitational attraction and planetary inertia", "critical"),
        },
        "Telugu": {
            "phonics_focus": "అలంకారాలు, శాస్త్రీయ విశ్లేషణ, క్లిష్ట సంయుక్తాక్షర ఉచ్చారణ",
            "learning_outcome": "శాస్త్రీయ భావనలను విశ్లేషణాత్మకంగా చదివి తార్కిక నిర్ధారణ చేయడం.",
            "vocab": [
                ("గురుత్వాకర్షణ", "Gravitational attraction", "gu-rut-vaa-kar-sha-na", "గు + రు + త్వా + క + ర్ష + ణ", "త-వ, ర-ష ఒత్తులు", "సూర్యుని గురుత్వాకర్షణ శక్తి గ్రహాలను కక్ష్యలో నిలుపుతుంది.", ["బలం", "జడత్వం"], "Astrophysics", "Advanced"),
                ("దీర్ఘవృత్తాకార", "Elliptical shape", "deer-gha-vrut-taa-kaa-ra", "దీ + ర్ఘ + వృ + త్తా + కా + ర", "త-త ఒత్తు", "గ్రహాలు సూర్యుని చుట్టూ దీర్ఘవృత్తాకార కక్ష్యలో తిరుగుతాయి.", ["కక్ష్య", "కేంద్రం"], "Astrophysics", "Challenge"),
            ],
            "passage_title": "సౌర కుటుంబం — గురుత్వాకర్షణ మరియు గ్రహ వర్గీకరణ",
            "passage": "సౌర కుటుంబంలో సూర్యుని అపారమైన గురుత్వాకర్షణ బలం మరియు గ్రహాల జడత్వం మధ్య సమతుల్యత వల్లే గ్రహాలు స్థిరమైన దీర్ఘవృత్తాకార కక్ష్యలలో చలిస్తాయి. అంతర్గత భూసంబంధ గ్రహాలు ఘన శిలా ఉపరితలంతో ఉండగా, గురుడు మరియు శని వంటి బాహ్య గ్రహాలు వాయు మండలాలతో ఏర్పడ్డాయి.",
            "question": ("అంతర్గత మరియు బాహ్య గ్రహాల మధ్య ప్రధాన భేదం ఏమిటి?", ["అంతర్గత గ్రహాలు శిలలతో, బాహ్య గ్రహాలు ప్రధానంగా వాయువులతో ఏర్పడ్డాయి", "అంతర్గత గ్రహాలు సూర్యుని చుట్టూ తిరగవు", "బాహ్య గ్రహాలకు గురుత్వాకర్షణ లేదు", "రెండింటికీ కక్ష్యలు లేవు"], "అంతర్గత గ్రహాలు శిలలతో, బాహ్య గ్రహాలు ప్రధానంగా వాయువులతో ఏర్పడ్డాయి", "critical"),
        },
    },
    "Class 9": {
        "stage": "Secondary (NCERT/CBSE / Cambridge Stage 9)",
        "board": "CBSE",
        "source_id": "SRC-CBSE-NCF-2025",
        "English": {
            "phonics_focus": "Academic register, multisyllabic stress, critical unseen prose analysis",
            "learning_outcome": "Skim, scan, and synthesize complex academic arguments accurately.",
            "vocab": [
                ("Algorithmic", "Step-by-step computational problem-solving procedure", "/ˌæl.ɡəˈrɪð.mɪk/", "Al-go-rith-mic", "th=/ð/ + -ic", "Algorithmic diagnostics help teachers spot subtle fluency bottlenecks.", ["heuristic", "diagnostics"], "Computing", "Advanced"),
                ("Linguistic", "Relating to language structure and phonetics", "/lɪŋˈɡwɪs.tɪk/", "Lin-guis-tic", "ng + ui blend", "Linguistic alignment distinguishes skipped words from substitutions.", ["phonology", "syntax"], "Language", "Advanced"),
            ],
            "passage_title": "Precision Literacy in Multilingual Classrooms",
            "passage": "Modern educational linguistics recognizes that oral reading fluency, orthographic decoding, and inferential comprehension develop along overlapping yet distinct trajectories. An evidence-based diagnostic platform separates genuine phonological difficulty from acoustic recording artifacts, empowering educators to tailor interventions without reducing learner confidence.",
            "question": ("Why must diagnostic platforms separate reading skills rather than collapsing them into one guess?", ["Because oral fluency, decoding, and comprehension can progress differently", "Because every student reads at the same speed", "Because comprehension requires no vocabulary", "Because recording artifacts always mean poor reading"], "Because oral fluency, decoding, and comprehension can progress differently", "critical"),
        },
        "Telugu": {
            "phonics_focus": "ప్రౌఢ వ్యాకరణం, పత్రికా-శాస్త్రీయ రచనలు, విమర్శనాత్మక పఠనం",
            "learning_outcome": "సంక్లిష్ట విద్యాపరమైన వ్యాసాలను చదివి అంతర్గత విమర్శను వ్యక్తీకరించడం.",
            "vocab": [
                ("బహుభాషా", "Multilingual", "ba-hu-bhaa-shaa", "బ + హు + భా + షా", "మహాప్రాణ భ, ష", "బహుభాషా నైపుణ్యం విద్యార్థుల ఆలోచనా శక్తిని విస్తరిస్తుంది.", ["మాతృభాష", "అభ్యసనం"], "Language", "Advanced"),
                ("విశ్లేషణాత్మక", "Analytical / Critical", "vish-le-sha-naat-ma-ka", "వి + శ్లే + ష + ణా + త్మ + క", "శ-ల, త-మ ఒత్తులు", "విశ్లేషణాత్మక పఠనం భావ స్పష్టతను పెంచుతుంది.", ["తర్కం", "అవగాహన"], "Academic", "Advanced"),
            ],
            "passage_title": "బహుభాషా అభ్యసనలో విశ్లేషణాత్మక పఠనం",
            "passage": "సమకాలీన విద్యా శాస్త్రం ప్రకారం ఉచ్చారణ స్పష్టత, అక్షర దోష నివారణ మరియు అర్థగ్రహణ సామర్థ్యం వేర్వేరు అభ్యసన సంకేతాలు. విశ్లేషణాత్మక పఠనం ద్వారా విద్యార్థులు తమ బలహీనతలను గుర్తించి ఆత్మవిశ్వాసంతో పురోగమిస్తారు.",
            "question": ("పాఠం ప్రకారం ఉచ్చారణ మరియు అర్థగ్రహణను వేర్వేరుగా ఎందుకు చూడాలి?", ["అవి విద్యార్థులలో వేర్వేరు వేగంతో అభివృద్ధి చెందుతాయి కాబట్టి", "అవి ఒకే పరీక్షతో తెలుస్తాయి కాబట్టి", "తెలుగులో ఉచ్చారణ అవసరం లేదు కాబట్టి", "వ్యాకరణం చదవకూడదు కాబట్టి"], "అవి విద్యార్థులలో వేర్వేరు వేగంతో అభివృద్ధి చెందుతాయి కాబట్టి", "critical"),
        },
    },
    "Class 10": {
        "stage": "Secondary (NCERT/CBSE Board Level)",
        "board": "NCERT",
        "source_id": "SRC-NCERT-EL-2025",
        "English": {
            "phonics_focus": "High-density STEM & astronomical terminology, rhetorical precision",
            "learning_outcome": "Interpret advanced domain terminology, synthesize evidence, and evaluate tone.",
            "vocab": [
                ("Thermonuclear", "Relating to atomic fusion at extreme core temperatures", "/ˌθɜː.məʊˈnjuː.kli.ər/", "Ther-mo-nu-cle-ar", "th digraph + compound", "Solar radiation originates from thermonuclear hydrogen fusion in the core.", ["fusion", "plasma"], "Astrophysics", "Challenge"),
                ("Heliocentric", "Having the Sun as the gravitational center", "/ˌhiː.li.əʊˈsen.trɪk/", "He-li-o-cen-tric", "helio- + centric", "The heliocentric model transformed planetary astronomy.", ["astrophysics", "orbit"], "Astrophysics", "Challenge"),
            ],
            "passage_title": "Solar System — Heliocentric Dynamics and Stellar Evolution",
            "passage": "Within the heliocentric architecture of our Solar System, solar luminosity arises from sustained thermonuclear fusion converting hydrogen into helium inside the Sun's dense plasma core. Beyond Mars, the frost line marks where volatile compounds condense into icy planetesimals, explaining the compositional divergence between silicate inner worlds, gas-envelope giants, and distant Kuiper Belt objects.",
            "question": ("What explains the compositional difference between inner rocky planets and outer giants beyond the frost line?", ["Lower temperatures beyond the frost line allowed volatile ices and gases to condense", "Inner planets lack gravitational fields", "Thermonuclear fusion occurs inside Jupiter", "The Kuiper Belt blocks solar gravity completely"], "Lower temperatures beyond the frost line allowed volatile ices and gases to condense", "critical"),
        },
        "Telugu": {
            "phonics_focus": "బోర్డు స్థాయి సాహిత్య విమర్శ, ఖగోళ శాస్త్ర పరిభాష",
            "learning_outcome": "ఉన్నత స్థాయి శాస్త్రీయ మరియు సాహిత్య గ్రంథాలను నిర్దుష్టంగా పఠించి వ్యాఖ్యానించడం.",
            "vocab": [
                ("సూర్యకేంద్రక", "Heliocentric", "soor-ya-ken-dra-ka", "సూ + ర్య + కేం + ద్ర + క", "ర-య, ద-ర ఒత్తులు", "సూర్యకేంద్రక సిద్ధాంతం ఆధునిక ఖగోళ శాస్త్రానికి పునాది వేసింది.", ["ఖగోళశాస్త్రం", "సిద్ధాంతం"], "Astrophysics", "Challenge"),
                ("కేంద్రక సంలీనం", "Thermonuclear fusion", "ken-dra-ka sam-lee-nam", "కేం + ద్ర + క + సం + లీ + నం", "ద-ర సంయుక్తాక్షరం", "సూర్యుని అంతర్భాగంలో హైడ్రోజన్ కేంద్రక సంలీనం ద్వారా శక్తి ఉత్పన్నమవుతుంది.", ["శక్తి", "హీలియం"], "Astrophysics", "Challenge"),
            ],
            "passage_title": "సౌర కుటుంబం — సూర్యకేంద్రక విధానం మరియు ఖగోళ పరిణామం",
            "passage": "సూర్యకేంద్రక సౌర వ్యవస్థలో అపారమైన ఉష్ణోగ్రత గల సూర్యుని అంతర్భాగంలో జరిగే హైడ్రోజన్ కేంద్రక సంలీనం వల్ల నిరంతర సౌర శక్తి విడుదలవుతుంది. అంగారకుడి ఆవల ఉన్న హిమరేఖ దాటిన తర్వాత అస్థిర వాయువులు ఘనీభవించడం వల్లే అంతర్గత శిలా గ్రహాలకు, బాహ్య వాయు-మంచు దిగ్గజ గ్రహాలకు మధ్య నిర్మాణ వైవిధ్యం ఏర్పడింది.",
            "question": ("సూర్యుని శక్తికి మూల కారణం ఏమిటి?", ["సూర్యుని అంతర్భాగంలో జరిగే హైడ్రోజన్ కేంద్రక సంలీనం", "చంద్రుని గురుత్వాకర్షణ శక్తి", "భూమిపై కురిసే వర్షాలు", "కైపర్ బెల్ట్ మంచు"], "సూర్యుని అంతర్భాగంలో జరిగే హైడ్రోజన్ కేంద్రక సంలీనం", "critical"),
        },
    },
}

# Dedicated Solar System multi-class showcase levels (Phases 4 & 5)
SOLAR_SYSTEM_SHOWCASE_CLASSES = ["Class 1", "Class 3", "Class 5", "Class 8", "Class 10"]


def _build_seed_records() -> Dict[str, List[Dict[str, Any]]]:
    items: List[Dict[str, Any]] = []
    vocab_rows: List[Dict[str, Any]] = []
    questions: List[Dict[str, Any]] = []

    for cls_idx, cls_name in enumerate(ALL_CLASS_LEVELS):
        cfg = CLASS_CURRICULUM_MATRIX[cls_name]
        board = cfg["board"]
        source_id = cfg["source_id"]
        for lang in SUPPORTED_LANGUAGES:
            lcfg = cfg[lang]
            p_text = lcfg["passage"]
            words = p_text.split()
            sents = max(1, p_text.count(".") + p_text.count("!") + p_text.count("?"))
            # Determine representative difficulty tier based on class band
            if cls_idx <= 3:
                diff = "Beginner"
            elif cls_idx <= 5:
                diff = "Developing"
            elif cls_idx <= 8:
                diff = "Intermediate"
            elif cls_idx <= 11:
                diff = "Advanced"
            else:
                diff = "Challenge"

            item_id = f"LIB-{lang[:2].upper()}-{cls_name.replace(' ', '').upper()}-01"
            topic = "Solar System" if "Solar System" in lcfg["passage_title"] or "సౌర కుటుంబం" in lcfg["passage_title"] else lcfg["passage_title"]
            items.append({
                "item_id": item_id,
                "class_level": cls_name,
                "language": lang,
                "board": board,
                "difficulty_tier": diff,
                "content_type": "passage",
                "topic": topic,
                "title": lcfg["passage_title"],
                "body_text": p_text,
                "syllable_data_json": json.dumps({"phonics_focus": lcfg["phonics_focus"]}),
                "metadata_json": json.dumps({
                    "stage": cfg["stage"],
                    "learning_outcome": lcfg["learning_outcome"],
                    "word_count": len(words),
                    "sentence_count": sents,
                    "estimated_reading_sec": max(15, int(len(words) * 1.1)),
                }),
                "source_id": source_id,
                "verification_status": "supplemental_original",
            })

            # Add phonics/orthography concept item per class
            items.append({
                "item_id": f"PHON-{lang[:2].upper()}-{cls_name.replace(' ', '').upper()}-01",
                "class_level": cls_name,
                "language": lang,
                "board": board,
                "difficulty_tier": diff,
                "content_type": "phonics",
                "topic": lcfg["phonics_focus"],
                "title": f"{cls_name} {lang} Phonics & Decoding Focus",
                "body_text": f"Focus: {lcfg['phonics_focus']}. Outcome: {lcfg['learning_outcome']}",
                "syllable_data_json": json.dumps({"stage": cfg["stage"]}),
                "metadata_json": json.dumps({"stage": cfg["stage"]}),
                "source_id": source_id,
                "verification_status": "verified_curriculum_topic",
            })

            for v_idx, v in enumerate(lcfg["vocab"], start=1):
                word, meaning, pron, syl, pattern, ex_sent, rel_words, subj, v_diff = v
                vocab_rows.append({
                    "vocab_id": f"VOC-{lang[:2].upper()}-{cls_name.replace(' ', '').upper()}-{v_idx:02d}",
                    "item_id": item_id,
                    "class_level": cls_name,
                    "language": lang,
                    "difficulty_tier": v_diff,
                    "word": word,
                    "meaning": meaning,
                    "pronunciation_guide": pron,
                    "syllable_split": syl,
                    "spelling_pattern": pattern,
                    "example_sentence": ex_sent,
                    "related_words_json": json.dumps(rel_words),
                    "subject_tag": subj,
                })

            q_text, opts, ans, skill_type = lcfg["question"]
            questions.append({
                "question_id": f"Q-{lang[:2].upper()}-{cls_name.replace(' ', '').upper()}-01",
                "item_id": item_id,
                "class_level": cls_name,
                "language": lang,
                "skill_type": skill_type,
                "question_text": q_text,
                "options_json": json.dumps(opts),
                "correct_answer": ans,
                "explanation": f"Aligned with {cls_name} ({board}) — {skill_type} comprehension.",
            })

    return {"items": items, "vocab": vocab_rows, "questions": questions}


def seed_curriculum_library_to_db() -> None:
    """Idempotently seed official curriculum sources and all 14-class Telugu & English items."""
    init_auth_tables()
    records = _build_seed_records()
    conn = get_connection()
    cur = conn.cursor()
    try:
        for src in OFFICIAL_CURRICULUM_SOURCES:
            cur.execute(
                """
                INSERT OR REPLACE INTO akshara_curriculum_sources
                (source_id, country, board, curriculum_name, academic_year, title, url, license_note, verification_status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    src["source_id"], src["country"], src["board"], src["curriculum_name"],
                    src["academic_year"], src["title"], src["url"], src["license_note"], src["verification_status"],
                ),
            )
        for it in records["items"]:
            cur.execute(
                """
                INSERT OR REPLACE INTO akshara_content_items
                (item_id, class_level, language, board, difficulty_tier, content_type, topic, title, body_text, syllable_data_json, metadata_json, source_id, verification_status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    it["item_id"], it["class_level"], it["language"], it["board"], it["difficulty_tier"],
                    it["content_type"], it["topic"], it["title"], it["body_text"],
                    it["syllable_data_json"], it["metadata_json"], it["source_id"], it["verification_status"],
                ),
            )
        for voc in records["vocab"]:
            cur.execute(
                """
                INSERT OR REPLACE INTO akshara_vocab_entries
                (vocab_id, item_id, class_level, language, difficulty_tier, word, meaning, pronunciation_guide, syllable_split, spelling_pattern, example_sentence, related_words_json, subject_tag)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    voc["vocab_id"], voc["item_id"], voc["class_level"], voc["language"], voc["difficulty_tier"],
                    voc["word"], voc["meaning"], voc["pronunciation_guide"], voc["syllable_split"],
                    voc["spelling_pattern"], voc["example_sentence"], voc["related_words_json"], voc["subject_tag"],
                ),
            )
        for q in records["questions"]:
            cur.execute(
                """
                INSERT OR REPLACE INTO akshara_comprehension_bank
                (question_id, item_id, class_level, language, skill_type, question_text, options_json, correct_answer, explanation)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    q["question_id"], q["item_id"], q["class_level"], q["language"], q["skill_type"],
                    q["question_text"], q["options_json"], q["correct_answer"], q["explanation"],
                ),
            )
        conn.commit()
    finally:
        conn.close()


def get_class_library(
    class_level: str = "Class 4",
    language: str = "English",
    difficulty_tier: str = "All",
    board: str = "All",
    include_next_class: bool = False,
) -> Dict[str, Any]:
    """
    Retrieve class-specific passages, phonics focus, vocabulary, comprehension questions,
    and curriculum provenance from SQLite (seeding automatically if needed).
    Supports cross-class exploration (include_next_class=True).
    """
    seed_curriculum_library_to_db()
    target_classes = [class_level] if class_level in ALL_CLASS_LEVELS else ["Class 4"]
    if include_next_class:
        idx = ALL_CLASS_LEVELS.index(target_classes[0])
        if idx + 1 < len(ALL_CLASS_LEVELS):
            target_classes.append(ALL_CLASS_LEVELS[idx + 1])

    conn = get_connection()
    cur = conn.cursor()
    try:
        placeholders = ",".join("?" for _ in target_classes)
        params: List[Any] = [*target_classes, language]
        query = f"""
            SELECT c.*, s.title AS source_title, s.url AS source_url, s.curriculum_name
            FROM akshara_content_items c
            LEFT JOIN akshara_curriculum_sources s ON c.source_id = s.source_id
            WHERE c.class_level IN ({placeholders}) AND c.language = ?
        """
        if difficulty_tier != "All":
            query += " AND c.difficulty_tier = ?"
            params.append(difficulty_tier)
        if board != "All":
            query += " AND c.board = ?"
            params.append(board)

        items = [dict(r) for r in cur.execute(query, params).fetchall()]

        v_query = f"SELECT * FROM akshara_vocab_entries WHERE class_level IN ({placeholders}) AND language = ?"
        v_params: List[Any] = [*target_classes, language]
        if difficulty_tier != "All":
            v_query += " AND difficulty_tier = ?"
            v_params.append(difficulty_tier)
        vocab = [dict(r) for r in cur.execute(v_query, v_params).fetchall()]

        q_rows = [
            dict(r)
            for r in cur.execute(
                f"SELECT * FROM akshara_comprehension_bank WHERE class_level IN ({placeholders}) AND language = ?",
                [*target_classes, language],
            ).fetchall()
        ]
    finally:
        conn.close()

    for it in items:
        it["metadata"] = json.loads(it.get("metadata_json") or "{}")
        it["syllable_data"] = json.loads(it.get("syllable_data_json") or "{}")
    for q in q_rows:
        q["options"] = json.loads(q.get("options_json") or "[]")

    cls_cfg = CLASS_CURRICULUM_MATRIX.get(target_classes[0], CLASS_CURRICULUM_MATRIX["Class 4"])
    lang_cfg = cls_cfg.get(language, cls_cfg["English"])

    return {
        "class_level": target_classes[0],
        "explored_classes": target_classes,
        "language": language,
        "stage": cls_cfg["stage"],
        "board": cls_cfg["board"],
        "phonics_focus": lang_cfg["phonics_focus"],
        "learning_outcome": lang_cfg["learning_outcome"],
        "items": items,
        "passages": [it for it in items if it["content_type"] == "passage"],
        "phonics_items": [it for it in items if it["content_type"] == "phonics"],
        "vocab": vocab,
        "questions": q_rows,
    }


def get_solar_system_multiclass_comparison(language: str = "English") -> List[Dict[str, Any]]:
    """Return the multi-class Solar System progression across Class 1, 3, 5, 8, and 10."""
    seed_curriculum_library_to_db()
    rows = []
    for cls in SOLAR_SYSTEM_SHOWCASE_CLASSES:
        lib = get_class_library(class_level=cls, language=language)
        passage = lib["passages"][0] if lib["passages"] else {}
        rows.append({
            "class_level": cls,
            "stage": lib["stage"],
            "board": lib["board"],
            "title": passage.get("title", ""),
            "body_text": passage.get("body_text", ""),
            "word_count": passage.get("metadata", {}).get("word_count", 0),
            "difficulty_tier": passage.get("difficulty_tier", ""),
            "vocab_words": [v["word"] for v in lib["vocab"]],
            "verification_status": passage.get("verification_status", "supplemental_original"),
        })
    return rows

