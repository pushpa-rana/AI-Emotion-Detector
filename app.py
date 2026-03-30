import streamlit as st
from textblob import TextBlob
import pandas as pd

# 1. Page Configuration (Makes it look like a real website)
st.set_page_config(page_title="AI Emotion Engine", page_icon="🧠", layout="centered")

# 2. Sidebar for Professionalism
with st.sidebar:
    st.title("Settings & Info")
    st.info("This AI uses Natural Language Processing (NLP) to detect emotions in text.")
    st.markdown("---")
    st.write("Created by: **Pushpa Rana**")
    st.write("Role: AI & Data Science Specialist")

# 3. Main UI Header
st.title("🧠 AI Emotion Engine")
st.markdown("Analyze the sentiment of your customer reviews instantly.")

# 4. User Input Area
user_text = st.text_area("Enter text to analyze:", placeholder="I had a great experience with this service...", height=150)

# 5. Analysis Logic
if st.button("Run AI Analysis", type="primary"):
    if user_text.strip():
        blob = TextBlob(user_text)
        score = blob.sentiment.polarity
        
        # Create Columns for a balanced look
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric(label="Sentiment Score", value=f"{score:.2f}")
            
        with col2:
            if score > 0.1:
                st.success("Result: **POSITIVE** 😊")
            elif score < -0.1:
                st.error("Result: **NEGATIVE** 😞")
            else:
                st.warning("Result: **NEUTRAL** 😐")
        
        # 6. Visual Analytics (The "10/10" move)
        st.markdown("### 📊 Data Visualization")
        chart_data = pd.DataFrame({
            'Category': ['Negative', 'Neutral', 'Positive'],
            'Weight': [abs(min(score, 0)), 1 - abs(score), max(score, 0)]
        })
        st.bar_chart(chart_data.set_index('Category'))
        
    else:
        st.warning("⚠️ Please enter some text first.")
