# -*- coding: utf-8 -*-
"""
ACT Pre-Test question bank.
21 questions total: 7 Physics 101, 7 Technical English 1, 7 Mathematics 121.
Questions are stored MIXED (not grouped by subject) so they appear mixed to students.
Each question has: text, choices (A-D), correct letter, and subject tag.
"""

QUESTIONS = [
    # 1 - Physics
    {
        "subject": "Physics",
        "text": "ما وحدة قياس القوة؟",
        "choices": {"A": "جول", "B": "نيوتن", "C": "متر", "D": "ثانية"},
        "correct": "B",
    },
    # 2 - Technical English
    {
        "subject": "English",
        "text": "Choose the correct greeting.",
        "choices": {"A": "Hello", "B": "Blue", "C": "Table", "D": "Ten"},
        "correct": "A",
    },
    # 3 - Math
    {
        "subject": "Math",
        "text": "في العبارة 5x + 3، ما المتغير؟",
        "choices": {"A": "5", "B": "x", "C": "3", "D": "5x"},
        "correct": "B",
    },
    # 4 - Physics
    {
        "subject": "Physics",
        "text": "ما وحدة قياس كتلة الجسم؟",
        "choices": {"A": "نيوتن", "B": "كيلوجرام", "C": "جول", "D": "متر"},
        "correct": "B",
    },
    # 5 - Technical English
    {
        "subject": "English",
        "text": "Complete the sentence: \u201cI ___ Ali.\u201d",
        "choices": {"A": "am", "B": "is", "C": "are", "D": "be"},
        "correct": "A",
    },
    # 6 - Math
    {
        "subject": "Math",
        "text": "أي من الآتي يمثل حدًا ثابتًا؟",
        "choices": {"A": "7", "B": "7x", "C": "x²", "D": "-y"},
        "correct": "A",
    },
    # 7 - Physics
    {
        "subject": "Physics",
        "text": "ما وحدة قياس المسافة؟",
        "choices": {"A": "متر", "B": "كيلوجرام", "C": "نيوتن", "D": "ثانية"},
        "correct": "A",
    },
    # 8 - Technical English
    {
        "subject": "English",
        "text": "Which word is a country?",
        "choices": {"A": "Saudi Arabia", "B": "teacher", "C": "screwdriver", "D": "kilogram"},
        "correct": "A",
    },
    # 9 - Math
    {
        "subject": "Math",
        "text": "ما قيمة 2³؟",
        "choices": {"A": "5", "B": "6", "C": "8", "D": "9"},
        "correct": "C",
    },
    # 10 - Physics
    {
        "subject": "Physics",
        "text": "أي كمية تخبرنا بمدى سرعة حركة الجسم؟",
        "choices": {"A": "السرعة", "B": "الكتلة", "C": "الحرارة", "D": "اللون"},
        "correct": "A",
    },
    # 11 - Technical English
    {
        "subject": "English",
        "text": "Choose the opposite of \u201copen\u201d.",
        "choices": {"A": "closed", "B": "start", "C": "on", "D": "up"},
        "correct": "A",
    },
    # 12 - Math
    {
        "subject": "Math",
        "text": "ما درجة كثيرة الحدود 4x³ - 2x + 1؟",
        "choices": {"A": "1", "B": "2", "C": "3", "D": "4"},
        "correct": "D",
    },
    # 13 - Physics
    {
        "subject": "Physics",
        "text": "أي علاقة تُستخدم لحساب السرعة؟",
        "choices": {
            "A": "السرعة = المسافة ÷ الزمن",
            "B": "السرعة = الكتلة × الزمن",
            "C": "السرعة = القوة ÷ المسافة",
            "D": "السرعة = الزمن ÷ المسافة",
        },
        "correct": "A",
    },
    # 14 - Technical English
    {
        "subject": "English",
        "text": "Which word is a number?",
        "choices": {"A": "seven", "B": "wrench", "C": "closed", "D": "country"},
        "correct": "A",
    },
    # 15 - Math
    {
        "subject": "Math",
        "text": "أي زوج من الحدود التالية متشابه؟",
        "choices": {
            "A": "3x و 3y",
            "B": "2x² و -5x²",
            "C": "4x و 4x²",
            "D": "x و 1",
        },
        "correct": "B",
    },
    # 16 - Physics
    {
        "subject": "Physics",
        "text": "أي مثال يمثل قوة؟",
        "choices": {"A": "دفع الباب", "B": "لون الحقيبة", "C": "طول الطاولة", "D": "وقت الدرس"},
        "correct": "A",
    },
    # 17 - Technical English
    {
        "subject": "English",
        "text": "Which word is a tool?",
        "choices": {"A": "screwdriver", "B": "country", "C": "number", "D": "closed"},
        "correct": "A",
    },
    # 18 - Math
    {
        "subject": "Math",
        "text": "احسب قيمة 3x + 2 عندما x = 4.",
        "choices": {"A": "10", "B": "12", "C": "14", "D": "20"},
        "correct": "C",
    },
    # 19 - Physics
    {
        "subject": "Physics",
        "text": "أي مادة تسمح بمرور الكهرباء بسهولة؟",
        "choices": {"A": "النحاس", "B": "الزجاج", "C": "الخشب", "D": "البلاستيك"},
        "correct": "A",
    },
    # 20 - Technical English
    {
        "subject": "English",
        "text": "What does \u201cm\u201d mean?",
        "choices": {"A": "metre", "B": "minute", "C": "metal", "D": "motor"},
        "correct": "A",
    },
    # 21 - Math
    {
        "subject": "Math",
        "text": "ما ناتج 7 + 2 × 3؟",
        "choices": {"A": "27", "B": "13", "C": "15", "D": "9"},
        "correct": "B",
    },
]

SUBJECT_LABELS_AR = {
    "Physics": "الفيزياء 101",
    "English": "Technical English 1",
    "Math": "رياضيات 121",
}
