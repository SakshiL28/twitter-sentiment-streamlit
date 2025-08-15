import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

DATA_URL = "F:\\data anaylsis\\Streamlit Dev\\Tweets.csv"

st.title("Sentiment Analysis of Tweets about US Airlines")
st.sidebar.title("Sentiment Analysis of Tweets")
st.markdown("This application is a Streamlit dashboard used to analyze sentiments of tweets 🐦")
st.sidebar.markdown("This application is a Streamlit dashboard used to analyze sentiments of tweets 🐦")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_URL)
    data['tweet_created'] = pd.to_datetime(data['tweet_created'])
    return data

data = load_data()

st.sidebar.subheader("Show random tweet")
random_tweet = st.sidebar.radio('Sentiment', ('positive', 'neutral', 'negative'), key='random_tweet')
st.sidebar.markdown(data.query("airline_sentiment == @random_tweet")[["text"]].sample(n=1).iat[0, 0])

# Tweet count by sentiment with multiple chart types
st.sidebar.markdown("### Number of tweets by sentiment")
select = st.sidebar.selectbox('Visualization type', ['Bar plot', 'Pie chart', 'Line chart', 'Scatter plot', 'Histogram'], key='sentiment_plot_type')
sentiment_count = data['airline_sentiment'].value_counts()
sentiment_count = pd.DataFrame({'Sentiment': sentiment_count.index, 'Tweets': sentiment_count.values})

if not st.sidebar.checkbox("Hide", True, key='hide_sentiment_plot'):
    st.markdown("### Number of tweets by sentiment")
    if select == 'Bar plot':
        fig = px.bar(sentiment_count, x='Sentiment', y='Tweets', color='Tweets', height=500)
    elif select == 'Pie chart':
        fig = px.pie(sentiment_count, values='Tweets', names='Sentiment')
    elif select == 'Line chart':
        fig = px.line(sentiment_count, x='Sentiment', y='Tweets', markers=True)
    elif select == 'Scatter plot':
        fig = px.scatter(sentiment_count, x='Sentiment', y='Tweets', color='Sentiment', size='Tweets')
    elif select == 'Histogram':
        fig = px.histogram(sentiment_count, x='Sentiment', y='Tweets', color='Sentiment')
    st.plotly_chart(fig)

# Tweet location by hour
st.sidebar.subheader("When and where are users tweeting from?")
hour = st.sidebar.slider("Hour to look at", 0, 23, key='hour_slider')
modified_data = data[data['tweet_created'].dt.hour == hour]
if not st.sidebar.checkbox("Close", True, key='close_location_plot'):
    st.markdown("### Tweet locations based on time of day")
    st.markdown("%i tweets between %i:00 and %i:00" % (len(modified_data), hour, (hour + 1) % 24))
    st.map(modified_data)
    if st.sidebar.checkbox("Show raw data", False, key='show_raw_location'):
        st.write(modified_data)

# Tweets per airline with chart options
st.sidebar.subheader("Total number of tweets for each airline")
each_airline = st.sidebar.selectbox('Visualization type', ['Bar plot', 'Pie chart', 'Line chart'], key='airline_plot_type')
airline_sentiment_count = data.groupby('airline')['airline_sentiment'].count().sort_values(ascending=False)
airline_sentiment_count = pd.DataFrame({'Airline': airline_sentiment_count.index, 'Tweets': airline_sentiment_count.values.flatten()})
if not st.sidebar.checkbox("Close", True, key='close_airline_plot'):
    st.subheader("Total number of tweets for each airline")
    if each_airline == 'Bar plot':
        fig_1 = px.bar(airline_sentiment_count, x='Airline', y='Tweets', color='Tweets', height=500)
    elif each_airline == 'Pie chart':
        fig_1 = px.pie(airline_sentiment_count, values='Tweets', names='Airline')
    elif each_airline == 'Line chart':
        fig_1 = px.line(airline_sentiment_count, x='Airline', y='Tweets', markers=True)
    st.plotly_chart(fig_1)

# Sentiment breakdown by airline
@st.cache_data
def plot_sentiment(airline):
    df = data[data['airline'] == airline]
    count = df['airline_sentiment'].value_counts()
    count = pd.DataFrame({'Sentiment': count.index, 'Tweets': count.values.flatten()})
    return count

st.sidebar.subheader("Breakdown airline by sentiment")
choice = st.sidebar.multiselect('Pick airlines', ('US Airways', 'United', 'American', 'Southwest', 'Delta', 'Virgin America'), key='breakdown_airline_choice')
if len(choice) > 0:
    st.subheader("Breakdown airline by sentiment")
    breakdown_type = st.sidebar.selectbox('Visualization type', ['Pie chart', 'Bar plot'], key='breakdown_type')
    fig_3 = make_subplots(rows=1, cols=len(choice), subplot_titles=choice)

    if breakdown_type == 'Bar plot':
        for i in range(len(choice)):
            fig_3.add_trace(
                go.Bar(x=plot_sentiment(choice[i]).Sentiment, y=plot_sentiment(choice[i]).Tweets, showlegend=False),
                row=1, col=i+1
            )
    else:
        fig_3 = make_subplots(rows=1, cols=len(choice), specs=[[{'type': 'domain'}]*len(choice)], subplot_titles=choice)
        for i in range(len(choice)):
            fig_3.add_trace(
                go.Pie(labels=plot_sentiment(choice[i]).Sentiment, values=plot_sentiment(choice[i]).Tweets, showlegend=False),
                row=1, col=i+1
            )
    fig_3.update_layout(height=600, width=800)
    st.plotly_chart(fig_3)

# Histogram
st.sidebar.subheader("Sentiment count histogram by airline")
choice_hist = st.sidebar.multiselect('Pick airlines', ('US Airways', 'United', 'American', 'Southwest', 'Delta', 'Virgin America'), key='histogram_airlines')
if len(choice_hist) > 0:
    choice_data = data[data.airline.isin(choice_hist)]
    fig_0 = px.histogram(
        choice_data, x='airline', y='airline_sentiment',
        histfunc='count', color='airline_sentiment',
        facet_col='airline_sentiment', labels={'airline_sentiment': 'tweets'},
        height=600, width=800
    )
    st.plotly_chart(fig_0)

# Word cloud
st.sidebar.header("Word Cloud")
word_sentiment = st.sidebar.radio('Display word cloud for what sentiment?', ('positive', 'neutral', 'negative'), key='word_sentiment_choice')
if not st.sidebar.checkbox("Close", True, key='close_wordcloud'):
    st.subheader(f'Word cloud for {word_sentiment} sentiment')
    df = data[data['airline_sentiment'] == word_sentiment]
    words = ' '.join(df['text'])
    processed_words = ' '.join([word for word in words.split() if 'http' not in word and not word.startswith('@') and word != 'RT'])

    wordcloud = WordCloud(stopwords=STOPWORDS, background_color='white', width=800, height=640).generate(processed_words)
    fig, ax = plt.subplots()
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(f"Word cloud for {word_sentiment} sentiment", fontsize=14)
    st.pyplot(fig)

# Radar chart (new section)
st.sidebar.subheader("Radar chart for sentiment comparison")
if st.sidebar.checkbox("Show radar chart", False, key='radar_chart_checkbox'):
    categories = ['positive', 'neutral', 'negative']
    fig_radar = go.Figure()
    for airline in data['airline'].unique():
        sentiments = data[data['airline'] == airline]['airline_sentiment'].value_counts(normalize=True).reindex(categories, fill_value=0)
        fig_radar.add_trace(go.Scatterpolar(
            r=sentiments.values,
            theta=categories,
            fill='toself',
            name=airline
        ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True)),
        showlegend=True,
        title="Airline Sentiment Radar Chart"
    )
    st.plotly_chart(fig_radar)
