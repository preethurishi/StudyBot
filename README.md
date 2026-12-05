# StudyBot – AI-Powered Learning Assistant

An AI-powered learning assistant designed to help Computer Science students understand concepts, summarize study notes, practice quizzes, and prepare for examinations.

## 🌐 Live Website

[Open StudyBot](https://studybot-lnqdzyq64mqgw6bqqoannn.streamlit.app/)

## 🚀 Features

### 1. Dashboard
A central place to access StudyBot's learning features.

### 2. AI Chat Assistant
Ask questions and receive AI-powered explanations to support your learning.

### 3. Notes Summarizer
Convert lengthy study notes into concise and easy-to-understand summaries.

### 4. Quiz Generator
Generate practice quizzes to test your understanding of academic topics.

### 5. Exam Preparation
Create study plans based on your subject, available preparation time, and learning level.

### 6. About StudyBot
Learn about the purpose and capabilities of the application.

## 🛠️ Technologies Used

- Python
- Streamlit
- OpenAI API
- python-dotenv

## ⚙️ Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/preethurishi/StudyBot.git
   ```

2. Open the project folder:

   ```bash
   cd StudyBot
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file and add your OpenAI API key:

   ```text
   OPENAI_API_KEY=your_api_key_here
   ```

6. Start the application:

   ```bash
   streamlit run app.py
   ```

## 🔐 Security

- API credentials are stored in environment variables or Streamlit Secrets.
- The `.env` file is excluded from Git using `.gitignore`.
- Never publish your private API key.

## 🎯 Project Objective

The objective of StudyBot is to make learning more accessible, interactive, and effective for Computer Science students through AI-powered educational assistance.

## 👨‍💻 Repository

[GitHub – StudyBot](https://github.com/preethurishi/StudyBot)

## 🌍 Deployment

Deployed using Streamlit Community Cloud.

[Visit the Live Application](https://studybot-lnqdzyq64mqgw6bqqoannn.streamlit.app/)