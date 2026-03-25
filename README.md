# 🏥 Epic Art & Emmie: 2026 Ecosystem Prototype

A technical showcase exploring the integration of Ambient Clinical Listening (**Art**) and Intelligent Data Consolidation (**Emmie**) within the **MyChart Central** framework.


[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://omnie-emmie.streamlit.app/)

> **Live Application:** [https://omnie-emmie.streamlit.app/](https://omnie-emmie.streamlit.app/)

## 🎥 Project Demo
Click the image below to watch the prototype in action, demonstrating the Art (Ambient Listening) and Emmie (Data Consolidation) modules.

[![Watch the Demo](https://img.icons8.com/color/96/000000/video-playlist.png)](https://github.com/user-attachments/assets/c088da90-d351-4026-b7e5-fccd22baedca)

## 🚀 The Vision
As Epic rolls out MyChart Central across all 50 states, the primary challenge shifts from **portal access** to **data semantic interoperability.** This project demonstrates how Generative AI can bridge the gap between fragmented health systems (e.g., Mount Sinai and NYU Langone) to create a unified, patient-centric record.

## ✨ Key Features
- **Ambient Scribe (Art):** Real-time audio capture using Streamlit's native microphone input, processed via **OpenAI Whisper** for high-fidelity clinical transcription.
- **Data Harmonization (Emmie):** A GPT-4o powered agent that performs **Semantic Mapping** (standardizing inconsistent terms like "Glucose" vs "Blood Sugar") to resolve clinical fragmentation.
- **FHIR Interoperability:** Live data fetching from the **open.epic R4 Sandbox** using the Patient resource standard.
- **Defensive Programming:** Robust error handling for messy JSON structures (handling "Unknown Patient" data gracefully).

## 🛠️ Tech Stack
- **Language:** Python 3.13
- **Framework:** Streamlit (Web UI)
- **APIs:** OpenAI (GPT-4o & Whisper), Epic FHIR API
- **Security:** `python-dotenv` for local environment variable management (Secret Management)

### How to Run Locally
1. Clone the repo: `git clone https://github.com/m-kabir02/Omnie-Emmie.git`
2. Install dependencies: `pip install streamlit openai requests python-dotenv`
3. Add your `OPENAI_API_KEY` to a local `.env` file.
4. Run: `streamlit run app.py`

---
*Developed as part of a technical deep-dive into the Epic software intern ecosystem.*
