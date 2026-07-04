import streamlit as st
import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt

nltk.download("vader_lexicon")

sia = SentimentIntensityAnalyzer()

st.set_page_config(
    page_title="Twitter Sentiment Analysis",
    page_icon="🐦",
    layout="wide"
)

st.title("🐦 Twitter Sentiment Analysis Dashboard")

st.markdown("""
Analyze the sentiment of Twitter posts using **NLTK VADER Sentiment Analyzer**.

It predicts whether a tweet is:

🟢 Positive

🔴 Negative

⚪ Neutral
""")

st.divider()

option = st.radio(
    "Choose Analysis Type",
    ["Single Tweet", "Multiple Tweets"]
)

def get_sentiment(text):

    score = sia.polarity_scores(text)["compound"]

    if score >= 0.05:
        return "Positive", score

    elif score <= -0.05:
        return "Negative", score

    else:
        return "Neutral", score


# ----------------------------
# Single Tweet
# ----------------------------

if option == "Single Tweet":

    tweet = st.text_area(
        "Enter Tweet",
        height=150,
        placeholder="Example: Tesla stock is going up today!"
    )

    if st.button("Analyze Tweet"):

        if tweet.strip() == "":

            st.warning("Please enter a tweet.")

        else:

            sentiment, score = get_sentiment(tweet)

            if sentiment == "Positive":

                st.success(f"😊 {sentiment}")

            elif sentiment == "Negative":

                st.error(f"😡 {sentiment}")

            else:

                st.info(f"😐 {sentiment}")

            st.metric("Compound Score", round(score,3))

# ----------------------------
# Multiple Tweets
# ----------------------------

else:

    uploaded = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded:

        df = pd.read_csv(uploaded)

        column = st.selectbox(
            "Select Tweet Column",
            df.columns
        )

        sentiments = []
        scores = []

        for tweet in df[column]:

            sentiment, score = get_sentiment(str(tweet))

            sentiments.append(sentiment)
            scores.append(score)

        df["Sentiment"] = sentiments
        df["Score"] = scores

        st.success("Analysis Completed")

        st.dataframe(df.head(20))

        st.download_button(
            "Download Result CSV",
            df.to_csv(index=False),
            "Sentiment_Result.csv"
        )

        counts = df["Sentiment"].value_counts()

        col1,col2 = st.columns(2)

        with col1:

            fig,ax = plt.subplots()

            ax.pie(
                counts,
                labels=counts.index,
                autopct="%1.1f%%",
                startangle=90
            )

            ax.set_title("Sentiment Distribution")

            st.pyplot(fig)

        with col2:

            fig2,ax2 = plt.subplots()

            ax2.bar(
                counts.index,
                counts.values
            )

            ax2.set_ylabel("Tweets")

            ax2.set_title("Sentiment Count")

            st.pyplot(fig2)