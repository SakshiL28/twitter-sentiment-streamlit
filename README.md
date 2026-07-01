# Twitter Sentiment Streamlit

Interactive Streamlit dashboard for exploring sentiment in the bundled
`Tweets.csv` airline dataset. The app shows random tweet examples, sentiment
counts, airline breakdowns, location views, word clouds, and radar charts.

## Run Locally

Install the Python dependencies used by `airline.py`, then start Streamlit from
the repository root:

```bash
streamlit run airline.py
```

The app reads `Tweets.csv` from the repository root, so it works without editing
local Windows file paths.

## Optional Fresh X/Twitter Review

Keep the bundled airline dataset as the reproducible default. If you need to
compare the dashboard with newer public X/Twitter posts, collect a reviewed
source export first and keep it outside git.

Teams that already use OpenClaw can install TweetClaw as an optional source
review plugin:

```bash
openclaw plugins install npm:@xquik/tweetclaw
```

Use TweetClaw to collect public posts for the airline, hashtag, or topic you want
to compare. Review the export, then map only the required columns into a local
CSV with the same shape as `Tweets.csv`. Do not commit exports, credentials, or
private review notes.
