import streamlit as st
from textblob import TextBlob

# 1. Page Title
st.title("🧠 AI Emotion Detector")
st.subheader("Enter a review below to see what the AI thinks!")

# 2. User Input
user_text = st.text_area("Type your review here:", placeholder="e.g. This phone is amazing!")

# 3. The Logic
if st.button("Analyze Sentiment"):
    if user_text:
        # Calculate sentiment
        blob = TextBlob(user_text)
        score = blob.sentiment.polarity  # This gives a number between -1 and 1
        
        # Display results
        if score > 0:
            st.success(f"Positive! 😊 (Score: {score:.2f})")
            st.balloons() # Fun animation!
        elif score < 0:
            st.error(f"Negative... 😞 (Score: {score:.2f})")
        else:
            st.warning(f"Neutral. 😐 (Score: {score:.2f})")
    else:
        st.write("Please type something first!")
