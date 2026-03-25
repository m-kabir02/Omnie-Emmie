import streamlit as st
import openai
import requests
import os
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("Missing OpenAI API Key in .env file.")
    st.stop()

client = openai.OpenAI(api_key=api_key)

# UI Setup
st.set_page_config(page_title="Epic AI Prototype", page_icon="🏥", layout="wide")
st.markdown("""
    <style>
    .stApp { background-color: #fcfcfc; }
    .header-text { color: #c31e2e; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; }
    .card { background: white; padding: 1.5rem; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); border: 1px solid #eee; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='header-text'>Epic Art & Emmie: 2026 Innovation Prototype</h1>", unsafe_allow_html=True)
st.write("Solving Interoperability and Documentation gaps via Generative AI.")

# SIDEBAR
with st.sidebar:
    st.title("MyChart Central")
    st.text_input("Global Epic ID", "MOS-9928-NYC")
    st.success("Identity Verified Across 50 States")
    st.divider()
    st.write("### Agent Status")
    st.toggle("Art (Ambient Scribe)", True)
    st.toggle("Emmie (Patient Nav)", True)

# MODULE 1: ART (LIVE RECORDING)
st.subheader("🎙️ Art: Live Ambient Listening")
st.write("Record your patient visit directly below. Art will transcribe and summarize.")

# 2026 NATIVE STREAMLIT MIC RECORDER
audio_data = st.audio_input("Record Clinical Discussion")

transcript_text = ""
if audio_data:
    with st.spinner("Art is transcribing your session..."):
        # Whisper can take the bytes directly from st.audio_input
        transcript = client.audio.transcriptions.create(
            model="whisper-1", 
            file=audio_data
        )
        transcript_text = transcript.text
        st.success("Transcription Complete")
        st.info(f"**Draft Note:** {transcript_text}")

st.divider()

# MODULE 2: EMMIE (FHIR INTEGRATION)
st.subheader("🧩 Emmie: Semantic Data Consolidation")
st.write("Synthesizing data from NYU Langone and Mount Sinai Sandboxes.")

if st.button("Run Emmie Integration"):
    try:
        # Fetching from Epic Sandbox
        EPIC_URL = "https://fhir.epic.com/interconnect-fhir-oauth/api/FHIR/R4/Patient/e5waykBsb0IZO.9Yy68Z7Sg3"
        res = requests.get(EPIC_URL, headers={"Accept": "application/fhir+json"})
        pt = res.json()
        
        # --- NEW SAFETY CHECK ---
        # Instead of pt['name'][0]['text'], we check if 'name' exists first
        patient_display_name = "Unknown Patient"
        if 'name' in pt and len(pt['name']) > 0:
            patient_display_name = pt['name'][0].get('text', 'Name not provided')
        # ------------------------

        # Consolidation Logic
        prompt = f"""
        System: You are 'Emmie', Epic's Patient AI.
        Patient: {patient_display_name}
        Fragmented Data:
        - Hospital A: 'Glucose' = 115 mg/dL
        - Hospital B: 'Blood Sugar' = 140 mg/dL
        - Visit Context: {transcript_text if transcript_text else "No audio provided."}
        
        Task: Standardize the terminology and suggest a 'Unified Visit Agenda'.
        """
        
        response = client.chat.completions.create(model="gpt-4o", messages=[{"role": "user", "content": prompt}])
        
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown(f"### 🤖 Emmie's Intelligent Summary for {patient_display_name}")
        st.write(response.choices[0].message.content)
        st.markdown("</div>", unsafe_allow_html=True)
        
    except Exception as e:
        # This will now tell you EXACTLY which line is failing if it happens again
        st.error(f"Interoperability Error: {str(e)}")