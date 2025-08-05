import streamlit as st
from textblob import TextBlob

st.set_page_config(page_title="Sentiment Analysis App", layout="centered")
st.title("🧠 Sentiment Analysis Web App")

st.write("Enter a sentence or paragraph below to analyze the sentiment.")

user_input = st.text_area("Your Text", height=200)

if st.button("Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        blob = TextBlob(user_input)
        polarity = blob.sentiment.polarity

        if polarity > 0:
            sentiment = "😊 Positive"
        elif polarity < 0:
            sentiment = "😠 Negative"
        else:
            sentiment = "😐 Neutral"

        st.subheader("Sentiment:")
        st.success(sentiment)
        st.write(f"Polarity Score: `{polarity}`")
