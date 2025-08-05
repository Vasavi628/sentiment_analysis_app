<<<<<<< HEAD
# sentiment_analysis_app
Streamlit app for sentiment analysis using TextBlob
=======
# Sentiment Analysis Web App

This is a simple web application built using Streamlit and TextBlob that analyzes the sentiment (positive, negative, or neutral) of any input text.

## 🛠 Tech Stack
- Python
- Streamlit
- TextBlob

## 🚀 How to Run Locally in VS Code

1. **Clone or download** this project.
2. Open the project in **VS Code**.
3. Open a terminal and create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

4. **Install dependencies**:

```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

5. **Run the app**:

```bash
streamlit run app.py
```

## 🌐 How to Deploy on Streamlit Cloud

1. Push this project to a public GitHub repo.
2. Go to [Streamlit Cloud](https://share.streamlit.io/).
3. Click "New App", connect your GitHub, and select the repo.
4. Set the entry point to `app.py`.
5. Click "Deploy". Done!

## 🔗 How to Connect Project to GitHub from VS Code

1. Open the folder in VS Code.
2. Initialize Git:

```bash
git init
git add .
git commit -m "Initial commit"
```

3. Create a new GitHub repo online.
4. Link remote and push:

```bash
git remote add origin https://github.com/your-username/your-repo-name.git
git branch -M main
git push -u origin main
```
>>>>>>> e4dec19 (Initial commit)
