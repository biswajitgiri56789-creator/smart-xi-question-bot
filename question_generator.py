import random

# ================= FULL CHAPTER LIST =================

chapters = {

"Physics": [
"Physical World","Units and Measurements","Motion in a Straight Line",
"Motion in a Plane","Laws of Motion","Work Energy and Power",
"Centre of Mass","Rotational Motion","Gravitation",
"Mechanical Properties of Solids","Mechanical Properties of Fluids",
"Thermal Properties of Matter","Thermodynamics","Kinetic Theory",
"Oscillations","Waves"
],

"Chemistry": [
"Basic Concepts","Structure of Atom","Classification of Elements",
"Chemical Bonding","States of Matter","Thermodynamics",
"Equilibrium","Redox Reactions","Hydrogen",
"s-Block Elements","p-Block Elements",
"Organic Chemistry Basics","Hydrocarbons","Environmental Chemistry"
],

"Biology": [
"The Living World","Biological Classification","Plant Kingdom",
"Animal Kingdom","Morphology of Flowering Plants",
"Anatomy of Flowering Plants","Structural Organisation in Animals",
"Cell Structure","Biomolecules","Cell Cycle",
"Photosynthesis","Respiration","Plant Growth",
"Digestion","Breathing","Circulation",
"Excretion","Neural Control","Chemical Coordination"
],

"Mathematics": [
"Sets","Relations and Functions","Trigonometric Functions",
"Complex Numbers","Linear Inequalities","Permutations and Combinations",
"Binomial Theorem","Sequences and Series","Straight Lines",
"Conic Sections","Limits and Derivatives",
"Statistics","Probability"
],

"Computer Science": [
"Computer System","Number System","Boolean Algebra",
"Computer Software","Programming Concepts",
"Flowchart","Algorithm","Python Basics",
"Conditional Statements","Loops",
"Functions","Data Structures"
],

"History": [
"Ancient Civilizations","Vedic Age","Mauryan Empire",
"Gupta Period","Delhi Sultanate","Mughal Empire",
"Bhakti Movement","Revolt of 1857",
"Indian National Movement","World Wars"
],

"Geography": [
"Earth Origin","Interior of Earth","Rocks",
"Geomorphic Processes","Atmosphere",
"Climate","Oceanography",
"Soil","Natural Resources",
"Indian Physiography","Population"
],

"Political Science": [
"Constitution","Fundamental Rights","Directive Principles",
"Election System","Federalism",
"Parliament","Judiciary",
"Local Government","Political Parties"
],

"Philosophy": [
"Indian Philosophy","Charvaka","Buddhism",
"Jainism","Nyaya","Vedanta",
"Western Philosophy","Logic","Ethics"
],

"Education": [
"Meaning of Education","Aims of Education",
"Educational Psychology","Learning Process",
"Motivation","Intelligence",
"Curriculum","Evaluation"
],

"Accountancy": [
"Introduction to Accounting","Journal","Ledger",
"Trial Balance","Depreciation",
"Final Accounts","Rectification of Errors",
"Bills of Exchange","Bank Reconciliation"
],

"Business Studies": [
"Business Environment","Forms of Business",
"Management Principles","Planning",
"Organizing","Staffing",
"Directing","Controlling",
"Marketing","Consumer Protection"
],

"Economics": [
"Micro Economics","Demand","Supply",
"Elasticity","Production",
"Cost","Revenue","Market Structure",
"National Income","Indian Economy"
],

"বাংলা": [
"গদ্য","পদ্য","নাটক","প্রবন্ধ",
"ব্যাকরণ","রচনা","সারাংশ"
],

"English": [
"Prose","Poetry","Drama",
"Grammar","Writing Skills",
"Comprehension"
],

"Sanskrit": [
"व्याकरणम्","गद्यांशः",
"पद्यांशः","अनुवादः",
"समासः","संधिः"
]

}

# ================= 100+ PATTERNS =================

patterns_bn = [
"সংজ্ঞা দাও","ব্যাখ্যা করো","বিশ্লেষণ করো",
"উদাহরণসহ আলোচনা করো","পার্থক্য লেখো",
"চিত্রসহ ব্যাখ্যা করো","কারণ লিখো",
"তুলনা করো","সমালোচনা করো",
"সংক্ষেপে লেখো"
] * 15

patterns_en = [
"Define it","Explain it","Discuss in detail",
"Compare and contrast","Write short note",
"Describe briefly","Analyse it",
"State the importance","Illustrate with example"
] * 15

patterns_sa = [
"परिभाषां लिखतु","व्याख्या कुरुत",
"भेदं लिखतु","महत्त्वं लिखतु"
] * 30

# ================= GENERATOR =================

def generate_question(subject, language):

    chapter = random.choice(chapters.get(subject, ["General Topic"]))

    if language == "bn":
        pattern = random.choice(patterns_bn)
        return f"📌 {chapter} অধ্যায় থেকে — {pattern}।"

    elif language == "en":
        pattern = random.choice(patterns_en)
        return f"📌 From '{chapter}' — {pattern}."

    elif language == "sa":
        pattern = random.choice(patterns_sa)
        return f"📌 {chapter} अध्यायात् — {pattern}।"