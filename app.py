import datetime
import google.generativeai as genai
import streamlit as st

# Page layout configuration
st.set_page_config(page_title="Commercial Ziping Bazi Engine", page_icon="🔮", layout="wide")

st.title("🔮 Commercial Ziping Bazi Calculation Engine")
st.subheader("Master Joe Ng Classical 7-Engine & Climate Regulation Assessment")

# Sidebar for API Key
st.sidebar.header("🔑 Engine Settings")
api_key = st.sidebar.text_input("Enter Gemini API Key:", type="password", help="Get key from Google AI Studio")

# Input Form
st.header("📋 Client Birth Details")
col1, col2 = st.columns(2)

with col1:
    client_name = st.text_input("Client Name / ID", "TKW")
    gender = st.selectbox("Gender", ["Female (坤造)", "Male (乾造)"])

with col2:
    birth_date = st.date_input("Birth Date")
    (Allows birth dates from 1920 to 2030, defaulting to 1980-01-01):
birth_date = st.date_input(
    "Birth Date",
    value=datetime.date(1980, 1, 1),
    min_value=datetime.date(1920, 1, 1),
    max_value=datetime.date(2030, 12, 31),
)
    birth_time = st.time_input("Birth Time (Select 00:00 if Unknown)")

unknown_hour = st.checkbox("Birth Hour is Unknown (Trigger 3-Pillar Rectification Engine)")

# Generate Report Button
if st.button("🚀 Calculate & Generate Commercial Bazi Report", type="primary"):
    if not api_key:
        st.error("⚠️ Please enter your Gemini API Key in the left sidebar!")
    else:
        try:
            genai.configure(api_key=api_key)
            
            # Load Gemini Model with 7-Engine Rules
            model = genai.GenerativeModel(
                model_name="gemini-2.0-flash",
                system_instruction="""
You are an expert Ziping Bazi Engine trained strictly on Master Joe Ng's classical analysis rules.
Execute the 7-Engine Evaluation:
1. Month Branch Energy Hijack & Alliance Engine
2. Stem Transformation & Branch Clash Engine
3. Climate Regulation (Winter Fire / Summer Water) & Favourable Element 5-Tier Ordering (用, 喜, 闲, 仇, 忌)
4. Hidden Stem Micro-Scoring & Interaction Deductions
5. Luck Pillar 70% + Annual Year 30% Net Scoring
6. 80%+ Hit-Rate Milestone Verification
7. 3-Pillar & Unknown Hour Rectification Engine if hour is unknown.
Format the output as a professional, commercial Bazi report.
"""
            )
            
            hour_str = "UNKNOWN (Run 3-Pillar Mode & Verification Questions)" if unknown_hour else str(birth_time)
            prompt = f"Generate 7-Engine Bazi Report for: Name={client_name}, Gender={gender}, Date={birth_date}, Time={hour_str}"
            
            with st.spinner("🔮 Calculating Seasonal Energy Matrix & 7 Engines..."):
                response = model.generate_content(prompt)
                
            st.success("✅ Calculation Complete!")
            st.markdown(response.text)
            
        except Exception as e:
            st.error(f"Error calculating report: {e}")
