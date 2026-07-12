# 🎓 AI Learning Buddy

An AI-powered educational web application that helps students learn any topic interactively using **Google Gemini AI**. Users can enter a topic and choose different learning activities such as concept explanations, real-life examples, quizzes, or asking custom questions.

## 🚀 Live Demo

🔗 **Live Application:** https://sprite-unhook-curing.ngrok-free.dev/


## 📌 Features

* 📖 Explain concepts in simple language
* 🌍 Generate real-life examples
* 📝 Create multiple-choice quizzes with answers
* 💬 Ask custom questions about any topic
* ⚡ Fast AI responses powered by Google Gemini
* 🎨 Simple and user-friendly Streamlit interface

## 🛠️ Tech Stack

* Python
* Streamlit
* Google Gemini API
* Google Generative AI SDK
* ngrok (for deployment/testing)
* Google Colab

## 📂 Project Structure

```text
AI-Learning-Buddy/
│── app.py
│── requirements.txt
│── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repository.git
cd your-repository
```

### 2. Create a virtual environment (Optional)

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file or set your API key securely.

```python
GEMINI_API_KEY=YOUR_API_KEY
```

Never commit your API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📷 Application Workflow

1. Enter any learning topic.
2. Select an activity:

   * Explain Concept
   * Real-Life Example
   * Generate Quiz
   * Ask Anything
3. Click **Generate**.
4. Receive an AI-generated response instantly.


## 🔒 Environment Variables

Required:

```text
GEMINI_API_KEY=your_api_key
```

## 📋 Requirements

```text
streamlit
google-generativeai
python-dotenv
```

## 💡 Future Improvements

* User authentication
* Chat history
* PDF notes generation
* Voice input
* Multi-language support
* Dark mode
* Export quiz as PDF



---

⭐ If you found this project useful, don't forget to star the repository!
