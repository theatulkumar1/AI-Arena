import streamlit as st
import requests
from gtts import gTTS
from streamlit_mic_recorder import mic_recorder
import base64
import io
import urllib.request
import json

BACKEND = "http://localhost:8000"

LANG_MAP = {
    "hi": "hi-IN", "en": "en-IN",
    "bh": "hi-IN", "mr": "mr-IN", "pa": "pa-IN",
}

def recognize_audio(audio_bytes, lang_code="hi"):
    try:
        lang = LANG_MAP.get(lang_code, "hi-IN")
        url = ("https://www.google.com/speech-api/v2/recognize"
               "?output=json&lang=" + lang +
               "&key=AIzaSyBOti4mM-6x9WDnZIjIeyEU21OpBXqWBgw")
        req = urllib.request.Request(
            url, data=audio_bytes,
            headers={"Content-Type": "audio/l16; rate=16000"}
        )
        resp = urllib.request.urlopen(req, timeout=10).read().decode()
        for line in resp.strip().split("\n"):
            if line.strip():
                obj = json.loads(line)
                res = obj.get("result", [])
                if res:
                    return res[0]["alternative"][0]["transcript"]
        return ""
    except Exception:
        return ""

def speak(text, lang_code="hi"):
    GTTS_LANG = {"hi":"hi","en":"en","bh":"hi","mr":"mr","pa":"pa"}
    clean = text.replace("**","").replace("*","").replace("#","").replace("`","")
    tts = gTTS(text=clean[:2000], lang=GTTS_LANG.get(lang_code,"hi"), slow=False)
    buf = io.BytesIO()
    tts.write_to_fp(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    st.markdown(
        f'<audio autoplay controls style="width:100%;margin-top:8px">'
        f'<source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>',
        unsafe_allow_html=True
    )

# ── Language data ─────────────────────────────────────────────────────────────
LANGUAGES = {
    "🇮🇳 Hindi":"hi", "🇬🇧 English":"en",
    "🇮🇳 Bhojpuri":"bh", "🇮🇳 Marathi":"mr", "🇮🇳 Punjabi":"pa"
}

TEXT = {
    "hi": {
        "title":"🌱 Bhoomi AI",
        "subtitle":"Kisan ka AI sahayak — Apni fasal ki behtar care karein",
        "tab1":"💬 Fasal Salahkar","tab2":"🔍 Bimari Detector",
        "tab3":"🌦 Mausam","tab4":"💰 Mandi Bhav",
        "crop_label":"Fasal ka naam","crop_ph":"jaise: gehun, chawal, tamatar",
        "soil_label":"Mitti ka prakar",
        "loc_label":"Aapka shehar / zila","loc_ph":"jaise: Lucknow, Varanasi",
        "q_label":"Sawaal likhein","q_ph":"jaise: Mere tamatar ke patte peele ho rahe hain?",
        "or_speak":"Ya mic se bolein 👇",
        "ask_btn":"🌱 Salah lo","speak_btn":"🔊 Sunein",
        "quick_title":"Jaldi sawaal:",
        "quick_qs":["Beej kab bona chahiye?","Khad kab daalein?","Paani kitna dena hai?","Keede se kaise bachaye?"],
        "plan_title":"📋 Aaj Ka Action Plan","plan_btn":"🗓 Din ka plan banao",
        "state_label":"Rajya chunein",
        "disease_title":"Patte ki photo se bimari detect karein",
        "disease_info":"Patte ki clear photo upload karein — AI bimari aur ilaaj batayega",
        "upload_label":"Photo chunein","analyze_btn":"🔬 Analyze karo",
        "weather_title":"Live mausam aur khet salah",
        "city_label":"Shehar ka naam","city_ph":"jaise: Lucknow, Agra",
        "weather_btn":"🌤 Mausam dekho","ai_advice":"🌱 AI Ki Khet Salah",
        "market_title":"Live mandi bhav aur profit salah",
        "crop_select":"Fasal chunein","market_btn":"💹 Live bhav dekho",
        "sp_ai":"AI soch raha hai...","sp_w":"Mausam aa raha hai...",
        "sp_m":"Market data aa raha hai...","sp_d":"AI image dekh raha hai...",
        "sp_p":"Plan ban raha hai...",
        "err_q":"Sawaal likhein ya mic se bolein!","err_city":"Shehar likhein!",
        "err_b":"Backend se connect nahi hua","err_mic":"Awaaz nahi suni, dobara try karein",
        "mic_ok":"Suna",
        "temp":"Taapman","hum":"Nami","wind":"Hawa","cond":"Mausam",
        "mp":"Aaj ka bhav","pr":"Bhav range","mandi":"Mandi",
        "sys":"Tu ek expert Indian farming advisor hai. Jawab SIRF Hindi mein de, simple aur practical.",
        "mic_start":"🎤 Bolna shuru karein","mic_stop":"⏹ Band karo",
    },
    "en": {
        "title":"🌱 Bhoomi AI",
        "subtitle":"Farmer's AI assistant — Better care for your crops",
        "tab1":"💬 Crop Advisor","tab2":"🔍 Disease Detector",
        "tab3":"🌦 Weather","tab4":"💰 Market Prices",
        "crop_label":"Crop name","crop_ph":"e.g.: wheat, rice, tomato",
        "soil_label":"Soil type",
        "loc_label":"Your city / district","loc_ph":"e.g.: Lucknow, Varanasi",
        "q_label":"Write your question","q_ph":"e.g.: My tomato leaves are turning yellow?",
        "or_speak":"Or speak via mic 👇",
        "ask_btn":"🌱 Get Advice","speak_btn":"🔊 Listen",
        "quick_title":"Quick questions:",
        "quick_qs":["When to sow seeds?","When to add fertilizer?","How much water needed?","How to protect from pests?"],
        "plan_title":"📋 Today's Action Plan","plan_btn":"🗓 Create Day Plan",
        "state_label":"Select state",
        "disease_title":"Detect disease from leaf photo",
        "disease_info":"Upload a clear photo of the leaf — AI will detect disease and suggest treatment",
        "upload_label":"Choose photo","analyze_btn":"🔬 Analyze",
        "weather_title":"Live weather and farm advice",
        "city_label":"City name","city_ph":"e.g.: Lucknow, Agra",
        "weather_btn":"🌤 Check Weather","ai_advice":"🌱 AI Farm Advice",
        "market_title":"Live market prices and profit advice",
        "crop_select":"Select crop","market_btn":"💹 Check Live Prices",
        "sp_ai":"AI is thinking...","sp_w":"Fetching weather...",
        "sp_m":"Fetching market data...","sp_d":"AI analyzing image...",
        "sp_p":"Creating plan...",
        "err_q":"Write question or use mic!","err_city":"Enter city name!",
        "err_b":"Could not connect to backend","err_mic":"Could not hear, please try again",
        "mic_ok":"Heard",
        "temp":"Temperature","hum":"Humidity","wind":"Wind","cond":"Condition",
        "mp":"Modal Price","pr":"Price Range","mandi":"Market",
        "sys":"You are an expert Indian farming advisor. Reply ONLY in English, simple and practical.",
        "mic_start":"🎤 Start speaking","mic_stop":"⏹ Stop",
    },
    "bh": {
        "title":"🌱 Bhoomi AI",
        "subtitle":"Kisan ke AI sahayak — Apan fasal ke dekhbhal karein",
        "tab1":"💬 Fasal Salaah","tab2":"🔍 Bimari Dekho",
        "tab3":"🌦 Mausam","tab4":"💰 Mandi Bhav",
        "crop_label":"Fasal ke naam","crop_ph":"jaise: gehun, chawal, tamatar",
        "soil_label":"Mati ke prakar",
        "loc_label":"Aapan shehar","loc_ph":"jaise: Patna, Varanasi",
        "q_label":"Sawaal likhein","q_ph":"jaise: Hamaar tamatar ke patta peera?",
        "or_speak":"Ya mic se bolein 👇",
        "ask_btn":"🌱 Salaah lo","speak_btn":"🔊 Sunein",
        "quick_title":"Jaldi sawaal:",
        "quick_qs":["Beej kab bonai?","Khad kab daalein?","Pani kitna dein?","Keeda se kaise bachein?"],
        "plan_title":"📋 Aaj Ke Plan","plan_btn":"🗓 Din ke plan banao",
        "state_label":"Rajya chunein",
        "disease_title":"Patta ke photo se bimari dekho",
        "disease_info":"Patta ke saaf photo upload karein",
        "upload_label":"Photo chunein","analyze_btn":"🔬 Dekho",
        "weather_title":"Live mausam aur khet salaah",
        "city_label":"Shehar ke naam","city_ph":"jaise: Patna, Lucknow",
        "weather_btn":"🌤 Mausam dekho","ai_advice":"🌱 AI Ke Salaah",
        "market_title":"Mandi bhav aur profit salaah",
        "crop_select":"Fasal chunein","market_btn":"💹 Bhav dekho",
        "sp_ai":"AI sochata ba...","sp_w":"Mausam aa raha ba...",
        "sp_m":"Market data aa raha ba...","sp_d":"AI photo dekh raha ba...",
        "sp_p":"Plan ban raha ba...",
        "err_q":"Sawaal likhein ya mic se bolein!","err_city":"Shehar likhein!",
        "err_b":"Backend se connect nahi bha","err_mic":"Awaaz nahi sunai, dobara try karein",
        "mic_ok":"Sun liya",
        "temp":"Taapman","hum":"Nami","wind":"Hawa","cond":"Mausam",
        "mp":"Aaj ke bhav","pr":"Bhav range","mandi":"Mandi",
        "sys":"Tu ek expert Indian farming advisor hau. Jawab SIRF Bhojpuri mein de.",
        "mic_start":"🎤 Bolna shuru karein","mic_stop":"⏹ Band karo",
    },
    "mr": {
        "title":"🌱 Bhoomi AI",
        "subtitle":"शेतकऱ्याचा AI सहाय्यक — आपल्या पिकाची चांगली काळजी घ्या",
        "tab1":"💬 पीक सल्लागार","tab2":"🔍 रोग शोधक",
        "tab3":"🌦 हवामान","tab4":"💰 बाजारभाव",
        "crop_label":"पिकाचे नाव","crop_ph":"उदा: गहू, तांदूळ, टोमॅटो",
        "soil_label":"मातीचा प्रकार",
        "loc_label":"आपले शहर","loc_ph":"उदा: पुणे, नाशिक",
        "q_label":"प्रश्न लिहा","q_ph":"उदा: माझ्या टोमॅटोची पाने पिवळी होत आहेत?",
        "or_speak":"किंवा माइकने बोला 👇",
        "ask_btn":"🌱 सल्ला घ्या","speak_btn":"🔊 ऐका",
        "quick_title":"त्वरित प्रश्न:",
        "quick_qs":["बियाणे कधी पेरावे?","खत कधी द्यावे?","किती पाणी द्यावे?","कीड कशी टाळावी?"],
        "plan_title":"📋 आजचा कृती आराखडा","plan_btn":"🗓 दिवसाचा आराखडा",
        "state_label":"राज्य निवडा",
        "disease_title":"पानाच्या फोटोवरून रोग शोधा",
        "disease_info":"पानाचा स्पष्ट फोटो अपलोड करा",
        "upload_label":"फोटो निवडा","analyze_btn":"🔬 विश्लेषण करा",
        "weather_title":"लाइव्ह हवामान आणि शेती सल्ला",
        "city_label":"शहराचे नाव","city_ph":"उदा: पुणे, नागपूर",
        "weather_btn":"🌤 हवामान पाहा","ai_advice":"🌱 AI चा सल्ला",
        "market_title":"लाइव्ह बाजारभाव आणि नफा सल्ला",
        "crop_select":"पीक निवडा","market_btn":"💹 लाइव्ह भाव पाहा",
        "sp_ai":"AI विचार करत आहे...","sp_w":"हवामान येत आहे...",
        "sp_m":"बाजार डेटा येत आहे...","sp_d":"AI फोटो पाहत आहे...",
        "sp_p":"आराखडा तयार होत आहे...",
        "err_q":"प्रश्न लिहा किंवा माइक वापरा!","err_city":"शहराचे नाव लिहा!",
        "err_b":"Backend शी कनेक्ट झाले नाही","err_mic":"आवाज ऐकू आला नाही",
        "mic_ok":"ऐकले",
        "temp":"तापमान","hum":"आर्द्रता","wind":"वारा","cond":"हवामान",
        "mp":"आजचा भाव","pr":"भाव श्रेणी","mandi":"बाजार",
        "sys":"तू एक expert Indian farming advisor आहेस. उत्तर फक्त मराठीत दे.",
        "mic_start":"🎤 बोलणे सुरू करा","mic_stop":"⏹ थांबा",
    },
    "pa": {
        "title":"🌱 Bhoomi AI",
        "subtitle":"ਕਿਸਾਨ ਦਾ AI ਸਹਾਇਕ — ਆਪਣੀ ਫਸਲ ਦੀ ਵਧੀਆ ਦੇਖਭਾਲ ਕਰੋ",
        "tab1":"💬 ਫਸਲ ਸਲਾਹਕਾਰ","tab2":"🔍 ਬਿਮਾਰੀ ਖੋਜਕ",
        "tab3":"🌦 ਮੌਸਮ","tab4":"💰 ਮੰਡੀ ਭਾਅ",
        "crop_label":"ਫਸਲ ਦਾ ਨਾਮ","crop_ph":"ਜਿਵੇਂ: ਕਣਕ, ਚਾਵਲ, ਟਮਾਟਰ",
        "soil_label":"ਮਿੱਟੀ ਦੀ ਕਿਸਮ",
        "loc_label":"ਤੁਹਾਡਾ ਸ਼ਹਿਰ","loc_ph":"ਜਿਵੇਂ: ਲੁਧਿਆਣਾ, ਅੰਮ੍ਰਿਤਸਰ",
        "q_label":"ਸਵਾਲ ਲਿਖੋ","q_ph":"ਜਿਵੇਂ: ਮੇਰੇ ਟਮਾਟਰ ਦੇ ਪੱਤੇ ਪੀਲੇ ਹੋ ਰਹੇ ਹਨ?",
        "or_speak":"ਜਾਂ ਮਾਈਕ ਨਾਲ ਬੋਲੋ 👇",
        "ask_btn":"🌱 ਸਲਾਹ ਲਓ","speak_btn":"🔊 ਸੁਣੋ",
        "quick_title":"ਜਲਦੀ ਸਵਾਲ:",
        "quick_qs":["ਬੀਜ ਕਦੋਂ ਬੀਜਣਾ?","ਖਾਦ ਕਦੋਂ ਪਾਉਣੀ?","ਪਾਣੀ ਕਿੰਨਾ ਦੇਣਾ?","ਕੀੜਿਆਂ ਤੋਂ ਕਿਵੇਂ ਬਚਾਈਏ?"],
        "plan_title":"📋 ਅੱਜ ਦੀ ਯੋਜਨਾ","plan_btn":"🗓 ਦਿਨ ਦੀ ਯੋਜਨਾ",
        "state_label":"ਰਾਜ ਚੁਣੋ",
        "disease_title":"ਪੱਤੇ ਦੀ ਫੋਟੋ ਤੋਂ ਬਿਮਾਰੀ ਲੱਭੋ",
        "disease_info":"ਪੱਤੇ ਦੀ ਸਾਫ਼ ਫੋਟੋ ਅਪਲੋਡ ਕਰੋ",
        "upload_label":"ਫੋਟੋ ਚੁਣੋ","analyze_btn":"🔬 ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ",
        "weather_title":"ਲਾਈਵ ਮੌਸਮ ਅਤੇ ਖੇਤ ਸਲਾਹ",
        "city_label":"ਸ਼ਹਿਰ ਦਾ ਨਾਮ","city_ph":"ਜਿਵੇਂ: ਲੁਧਿਆਣਾ, ਜਲੰਧਰ",
        "weather_btn":"🌤 ਮੌਸਮ ਦੇਖੋ","ai_advice":"🌱 AI ਦੀ ਸਲਾਹ",
        "market_title":"ਲਾਈਵ ਮੰਡੀ ਭਾਅ ਅਤੇ ਮੁਨਾਫ਼ਾ ਸਲਾਹ",
        "crop_select":"ਫਸਲ ਚੁਣੋ","market_btn":"💹 ਲਾਈਵ ਭਾਅ ਦੇਖੋ",
        "sp_ai":"AI ਸੋਚ ਰਿਹਾ ਹੈ...","sp_w":"ਮੌਸਮ ਆ ਰਿਹਾ ਹੈ...",
        "sp_m":"ਮੰਡੀ ਡੇਟਾ ਆ ਰਿਹਾ ਹੈ...","sp_d":"AI ਫੋਟੋ ਦੇਖ ਰਿਹਾ ਹੈ...",
        "sp_p":"ਯੋਜਨਾ ਬਣ ਰਹੀ ਹੈ...",
        "err_q":"ਸਵਾਲ ਲਿਖੋ ਜਾਂ ਮਾਈਕ ਵਰਤੋ!","err_city":"ਸ਼ਹਿਰ ਦਾ ਨਾਮ ਲਿਖੋ!",
        "err_b":"Backend ਨਾਲ ਕਨੈਕਟ ਨਹੀਂ ਹੋਇਆ","err_mic":"ਆਵਾਜ਼ ਨਹੀਂ ਸੁਣੀ",
        "mic_ok":"ਸੁਣਿਆ",
        "temp":"ਤਾਪਮਾਨ","hum":"ਨਮੀ","wind":"ਹਵਾ","cond":"ਮੌਸਮ",
        "mp":"ਅੱਜ ਦਾ ਭਾਅ","pr":"ਭਾਅ ਸੀਮਾ","mandi":"ਮੰਡੀ",
        "sys":"ਤੂੰ ਇੱਕ expert Indian farming advisor ਹੈਂ। ਜਵਾਬ ਸਿਰਫ਼ ਪੰਜਾਬੀ ਵਿੱਚ ਦੇ।",
        "mic_start":"🎤 ਬੋਲਣਾ ਸ਼ੁਰੂ ਕਰੋ","mic_stop":"⏹ ਰੋਕੋ",
    },
}

SOILS = {
    "hi":["दोमट","बलुई","चिकनी","काली","लाल"],
    "en":["Loamy","Sandy","Clay","Black","Red"],
    "bh":["दोमट","बलुई","चिकनी","काली","लाल"],
    "mr":["चिकट","वाळूयुक्त","काळी","लाल","गाळाची"],
    "pa":["ਦੋਮਟ","ਰੇਤਲੀ","ਚੀਕਣੀ","ਕਾਲੀ","ਲਾਲ"],
}
STATES = {
    "hi":["उत्तर प्रदेश","पंजाब","हरियाणा","महाराष्ट्र","मध्य प्रदेश","बिहार"],
    "en":["Uttar Pradesh","Punjab","Haryana","Maharashtra","Madhya Pradesh","Bihar"],
    "bh":["उत्तर प्रदेश","पंजाब","हरियाणा","महाराष्ट्र","मध्य प्रदेश","बिहार"],
    "mr":["महाराष्ट्र","उत्तर प्रदेश","पंजाब","हरियाणा","मध्य प्रदेश","बिहार"],
    "pa":["ਪੰਜਾਬ","ਹਰਿਆਣਾ","ਉੱਤਰ ਪ੍ਰਦੇਸ਼","ਮਹਾਰਾਸ਼ਟਰ","ਮੱਧ ਪ੍ਰਦੇਸ਼","ਬਿਹਾਰ"],
}
CROPS = ["Wheat","Rice","Tomato","Onion","Potato","Cotton","Soybean","Maize"]

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(page_title="Bhoomi AI", page_icon="🌱", layout="wide")
st.markdown("""
<style>
  .main-title  {font-size:2.8rem;font-weight:bold;color:#2d6a4f;text-align:center}
  .subtitle    {text-align:center;color:#555;margin-bottom:1rem;font-size:1.1rem}
  .result-box  {background:#f0f7f0;border-left:4px solid #2d6a4f;padding:1.2rem;border-radius:8px;margin-top:1rem;line-height:1.8}
  .weather-card{background:#e8f4fd;border-radius:10px;padding:1rem;text-align:center}
  .market-card {background:#fff8e1;border-radius:10px;padding:1.2rem;margin-top:1rem;line-height:1.8}
  .badge       {background:#2d6a4f;color:white;padding:3px 12px;border-radius:12px;font-size:0.8rem}
  .live-badge  {background:#1a7f37;color:white;padding:2px 8px;border-radius:10px;font-size:0.75rem}
  .mock-badge  {background:#856404;color:white;padding:2px 8px;border-radius:10px;font-size:0.75rem}
</style>
""", unsafe_allow_html=True)

col_l, _, _ = st.columns([1,2,1])
with col_l:
    sel = st.selectbox("🌐", list(LANGUAGES.keys()), label_visibility="collapsed")
lc = LANGUAGES[sel]
T  = TEXT[lc]

st.markdown(f'<p class="main-title">{T["title"]}</p>', unsafe_allow_html=True)
st.markdown(f'<p class="subtitle">{T["subtitle"]}</p>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([T["tab1"],T["tab2"],T["tab3"],T["tab4"]])

# ── TAB 1: CROP ADVISOR ───────────────────────────────────────────────────────
with tab1:
    st.markdown('<span class="badge">Groq Llama3</span>', unsafe_allow_html=True)
    c1, c2 = st.columns([2,1])
    with c1:
        crop     = st.text_input(T["crop_label"], placeholder=T["crop_ph"])
        soil     = st.selectbox(T["soil_label"],  SOILS.get(lc, SOILS["en"]))
        location = st.text_input(T["loc_label"],  placeholder=T["loc_ph"])
        if "q1" not in st.session_state: st.session_state.q1 = ""
        question = st.text_area(T["q_label"], value=st.session_state.q1,
                                placeholder=T["q_ph"], height=90, key="q1a")
        st.caption(T["or_speak"])
        a1 = mic_recorder(start_prompt=T["mic_start"], stop_prompt=T["mic_stop"],
                          key="mic1", format="wav")
        if a1 and a1.get("bytes"):
            heard = recognize_audio(a1["bytes"], lc)
            if heard:
                st.session_state.q1 = heard
                st.success(f"✅ {T['mic_ok']}: _{heard}_")
                st.rerun()
            else:
                st.warning(T["err_mic"])
    with c2:
        st.markdown(f"**{T['quick_title']}**")
        for q in T["quick_qs"]:
            if st.button(q, key=f"qq_{q}"):
                st.session_state.q1 = q
                st.rerun()

    fq = st.session_state.get("q1","") or question
    if st.button(T["ask_btn"], type="primary", use_container_width=True):
        if fq:
            with st.spinner(T["sp_ai"]):
                try:
                    r = requests.post(f"{BACKEND}/crop/advice",
                        data={"crop":crop,"soil":soil,"location":location,
                              "question":fq,"lang":T["sys"]}, timeout=30)
                    res = r.json().get("advice","Error")
                    st.markdown(f'<div class="result-box">{res}</div>', unsafe_allow_html=True)
                    if st.button(T["speak_btn"], key="spk1"): speak(res, lc)
                except Exception as e:
                    st.error(f"{T['err_b']}: {e}")
        else:
            st.warning(T["err_q"])

    st.divider()
    st.markdown(f"### {T['plan_title']}")
    sp = st.selectbox(T["state_label"], STATES.get(lc, STATES["en"]), key="stp")
    if st.button(T["plan_btn"], use_container_width=True):
        with st.spinner(T["sp_p"]):
            try:
                r = requests.post(f"{BACKEND}/crop/plan",
                    data={"state":sp,"lang":T["sys"]}, timeout=30)
                plan = r.json().get("plan","Error")
                st.markdown(f'<div class="result-box">{plan}</div>', unsafe_allow_html=True)
                if st.button(T["speak_btn"], key="spkp"): speak(plan, lc)
            except Exception as e:
                st.error(f"{T['err_b']}: {e}")

# ── TAB 2: DISEASE DETECTOR ───────────────────────────────────────────────────
with tab2:
    st.markdown('<span class="badge">Groq Llama 4 Vision</span>', unsafe_allow_html=True)
    st.subheader(T["disease_title"])
    st.info(T["disease_info"])
    up = st.file_uploader(T["upload_label"], type=["jpg","jpeg","png"])
    if up:
        c1, c2 = st.columns(2)
        with c1: st.image(up, use_column_width=True)
        with c2:
            if st.button(T["analyze_btn"], type="primary", use_container_width=True):
                with st.spinner(T["sp_d"]):
                    try:
                        r = requests.post(f"{BACKEND}/disease/detect",
                            files={"file":(up.name, up.getvalue(), up.type)}, timeout=40)
                        res = r.json().get("result","Error")
                        st.markdown(f'<div class="result-box">{res}</div>', unsafe_allow_html=True)
                        if st.button(T["speak_btn"], key="spk2"): speak(res, lc)
                    except Exception as e:
                        st.error(f"{T['err_b']}: {e}")

# ── TAB 3: WEATHER ────────────────────────────────────────────────────────────
with tab3:
    st.markdown('<span class="badge">OpenWeatherMap + Groq</span>', unsafe_allow_html=True)
    st.subheader(T["weather_title"])
    if "wc" not in st.session_state: st.session_state.wc = ""
    city = st.text_input(T["city_label"], value=st.session_state.wc, placeholder=T["city_ph"])
    st.caption(T["or_speak"])
    a3 = mic_recorder(start_prompt=T["mic_start"], stop_prompt=T["mic_stop"],
                      key="mic3", format="wav")
    if a3 and a3.get("bytes"):
        h3 = recognize_audio(a3["bytes"], lc)
        if h3:
            st.session_state.wc = h3
            st.success(f"✅ {T['mic_ok']}: _{h3}_")
            st.rerun()

    fc = st.session_state.get("wc","") or city
    if st.button(T["weather_btn"], type="primary"):
        if fc:
            with st.spinner(T["sp_w"]):
                try:
                    r = requests.get(f"{BACKEND}/weather/{fc}", timeout=20)
                    d = r.json()
                    if "error" in d:
                        st.error(d["error"])
                    else:
                        c1,c2,c3,c4 = st.columns(4)
                        with c1: st.markdown(f'<div class="weather-card"><h3>{d["temp"]}°C</h3><p>{T["temp"]}</p></div>', unsafe_allow_html=True)
                        with c2: st.markdown(f'<div class="weather-card"><h3>{d["humidity"]}%</h3><p>{T["hum"]}</p></div>', unsafe_allow_html=True)
                        with c3: st.markdown(f'<div class="weather-card"><h3>{d["wind"]} m/s</h3><p>{T["wind"]}</p></div>', unsafe_allow_html=True)
                        with c4: st.markdown(f'<div class="weather-card"><h3>{d["condition"].title()}</h3><p>{T["cond"]}</p></div>', unsafe_allow_html=True)
                        st.markdown(f"### {T['ai_advice']}")
                        st.markdown(f'<div class="result-box">{d["ai_advice"]}</div>', unsafe_allow_html=True)
                        if st.button(T["speak_btn"], key="spk3"): speak(d["ai_advice"], lc)
                except Exception as e:
                    st.error(f"{T['err_b']}: {e}")
        else:
            st.warning(T["err_city"])

# ── TAB 4: MARKET ─────────────────────────────────────────────────────────────
with tab4:
    st.markdown('<span class="badge">Agmarknet + Groq</span>', unsafe_allow_html=True)
    st.subheader(T["market_title"])
    c1,c2 = st.columns(2)
    with c1: fasal = st.selectbox(T["crop_select"], CROPS)
    with c2: state = st.selectbox(T["state_label"], STATES.get(lc, STATES["en"]), key="ms")
    if st.button(T["market_btn"], type="primary", use_container_width=True):
        with st.spinner(T["sp_m"]):
            try:
                r = requests.get(f"{BACKEND}/market/{fasal}/{state}", timeout=20)
                d = r.json()
                badge = '<span class="live-badge">LIVE</span>' if d.get("is_live") else '<span class="mock-badge">SAMPLE</span>'
                st.markdown(badge, unsafe_allow_html=True)
                c1,c2,c3 = st.columns(3)
                with c1: st.metric(T["mp"], f"₹{d['price']}/quintal")
                with c2: st.metric(T["pr"], f"₹{d['min']} – ₹{d['max']}")
                with c3: st.metric(T["mandi"], str(d.get("market","N/A")))
                st.markdown(f'<div class="market-card">{d["ai_advice"]}</div>', unsafe_allow_html=True)
                if st.button(T["speak_btn"], key="spk4"): speak(d["ai_advice"], lc)
            except Exception as e:
                st.error(f"{T['err_b']}: {e}")
