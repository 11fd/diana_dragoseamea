import streamlit as st

st.set_page_config(
    page_title="Dragostea Mea Diana ❤️",
    page_icon="🎄",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS – tipografie elegantă și ușor de citit
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:wght@400;600;700&family=Cormorant+Garamond:wght@500;600&display=swap');

    .stApp {
        background: linear-gradient(160deg, #0f0505 0%, #1a0a0a 25%, #2a0f0f 50%, #1a1a2e 100%);
        background-attachment: fixed;
    }

    .main-title {
        font-family: 'Great Vibes', cursive;
        font-size: 4.8rem;
        color: #ff7b7b;
        text-align: center;
        text-shadow: 0 0 28px rgba(255, 107, 107, 0.45);
        margin-bottom: 0;
        letter-spacing: 1px;
        line-height: 1.15;
    }

    .subtitle {
        font-family: 'Playfair Display', serif;
        font-size: 1.25rem;
        color: #e8c4b0;
        text-align: center;
        letter-spacing: 6px;
        text-transform: uppercase;
        margin-top: 6px;
        margin-bottom: 6px;
        font-weight: 500;
    }

    .year {
        font-family: 'Playfair Display', serif;
        font-size: 1.1rem;
        color: #c9a87c;
        text-align: center;
        letter-spacing: 5px;
        margin-bottom: 28px;
        font-weight: 500;
    }

    .divider {
        width: 150px;
        height: 2px;
        background: linear-gradient(90deg, transparent, #c9a87c, transparent);
        margin: 0 auto 42px auto;
    }

    .message-card {
        background: rgba(38, 14, 14, 0.88);
        border: 1px solid rgba(201, 168, 124, 0.32);
        border-radius: 18px;
        padding: 32px 36px;
        margin-bottom: 22px;
        text-align: center;
        box-shadow: 0 10px 32px rgba(0, 0, 0, 0.4);
        transition: all 0.3s ease;
    }

    .message-card:hover {
        transform: translateY(-3px);
        border-color: rgba(255, 120, 120, 0.45);
        box-shadow: 0 14px 40px rgba(0, 0, 0, 0.5);
    }

    .message-card p {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.48rem;
        line-height: 1.85;
        color: #f5ebe3;
        margin: 0;
        font-weight: 500;
        letter-spacing: 0.3px;
    }

    .emoji {
        font-size: 1.9rem;
        display: block;
        margin-bottom: 14px;
    }

    .final-box {
        background: linear-gradient(145deg, rgba(85, 18, 18, 0.95), rgba(38, 8, 8, 0.97));
        border: 1px solid rgba(255, 110, 110, 0.5);
        border-radius: 22px;
        padding: 48px 42px;
        margin-top: 52px;
        box-shadow: 0 0 55px rgba(255, 70, 70, 0.22);
        text-align: center;
    }

    .final-box p {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.48rem;
        line-height: 1.9;
        color: #fff0e8;
        margin-bottom: 30px;
        font-weight: 500;
        letter-spacing: 0.3px;
    }

    .signature {
        font-family: 'Great Vibes', cursive;
        font-size: 2.7rem;
        color: #ff7b7b;
        margin-top: 10px;
        text-shadow: 0 0 18px rgba(255, 107, 107, 0.35);
    }

    .hearts {
        font-size: 1.85rem;
        letter-spacing: 14px;
        margin-top: 18px;
        opacity: 0.92;
    }

    .footer {
        text-align: center;
        margin-top: 60px;
        font-size: 1rem;
        color: #b8a090;
        letter-spacing: 1.5px;
        font-family: 'Playfair Display', serif;
    }

    /* ascunde elemente streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Titlu
st.markdown('<h1 class="main-title">Dragostea Mea Diana</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Crăciun 2026</p>', unsafe_allow_html=True)
st.markdown('<p class="year">✦ 2026 ✦</p>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Mesaje de Crăciun
messages = [
    ("❄️", "În această iarnă magică, inima mea bate doar pentru tine.<br>Fiecare fulg de zăpadă îmi amintește de zâmbetul tău."),
    ("🎄", "Sub luminile bradului, te văd pe tine – cel mai frumos dar pe care l-am primit vreodată.<br>Tu ești lumina care încălzește totul în jurul meu."),
    ("✨", "Crăciunul fără tine ar fi doar o zi oarecare.<br>Cu tine, fiecare moment devine o amintire pe care o păstrez pentru totdeauna."),
    ("🕯️", "În lumina lumânărilor de Crăciun, ochii tăi strălucesc mai frumos decât toate stelele de pe cer."),
    ("🎁", "Dacă aș putea să-ți dau un singur cadou, ți-aș da inima mea. Dar ți-am dat-o deja, și e a ta pentru totdeauna."),
    ("🌟", "Tu ești steaua mea de Crăciun. Cea care mă ghidează, mă încălzește și îmi umple viața de sens."),
    ("🧣", "Chiar și în cele mai reci zile de iarnă, prezența ta mă face să simt căldura unui cămin adevărat."),
    ("❤️", "Îți mulțumesc că exiști, că mă iubești și că mă lași să te iubesc înapoi.<br>Ești casa mea, pacea mea și tot ce am nevoie."),
    ("🔔", "De fiecare dată când aud clopoțeii de Crăciun, mă gândesc la tine și la cât de norocos sunt că te am."),
    ("🦌", "Ca un ren care își găsește drumul acasă, inima mea te găsește pe tine în fiecare zi, indiferent unde aș fi."),
]

for emoji, text in messages:
    st.markdown(f"""
    <div class="message-card">
        <span class="emoji">{emoji}</span>
        <p>{text}</p>
    </div>
    """, unsafe_allow_html=True)

# Mesajul final
st.markdown("""
<div class="final-box">
    <p>
        Diana, te iubesc mai mult decât pot spune. Tu ești cadoul meu de Crăciun și sunt recunoscător că te am. 
        Am fost binecuvântat cu prezența ta și cu iubirea mea. Vreau ca noi doi să creăm ceva în acest viitor apropiat. 
        Vreau să arătăm la toți că iubirea încă mai există. Pentru mine mereu vei fi femeia mea numărul 1, 
        pentru că nu voi avea nevoie de niciuna – tu ești unica și singura mea femeie și doar cu tine vreau să îmbătrânesc. 
        Te iubesc mult rău de tot, Diana.
    </p>
    <div class="signature">Semnat Erik &lt;3</div>
    <div class="hearts">❤️ 🎄 ❤️</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<p class="footer">făcut cu tot sufletul • doar pentru tine • Crăciun 2026</p>', unsafe_allow_html=True)