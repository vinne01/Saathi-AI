# 💜 Saathi AI – Your Personal AI Companion

**Saathi AI** is an AI-powered personal companion designed to provide users with a comfortable space to express their feelings, discuss everyday life challenges, and get help with academic and technical questions.

Users can register or log in to their accounts and interact with Saathi AI through natural conversations using a friendly, female-sounding AI voice. Whether someone wants to share their feelings, talk about personal challenges, receive motivation, discuss their daily routine, or understand a difficult subject, Saathi AI aims to make these interactions simple, supportive, and accessible.

Built using **Python, Streamlit, Google Gemini API, Sarvam AI, and Supabase**, Saathi AI combines conversational AI, emotion detection, voice interaction, and database integration in one application.

Saathi AI is designed to be more than a question-answering chatbot. It provides a conversational experience where users can express themselves naturally and receive thoughtful, context-aware responses.

## 🚀 Live Demo

Try Saathi AI here:

**[Open Saathi AI – Live Application](https://apnasaathi.streamlit.app/)**

Create an account or log in and start interacting with your AI companion.

## 🚀 Features

- **User Registration & Login:** Users can create an account and securely access their personal application experience.
- **AI-Powered Conversations:** Chat naturally with Saathi AI about everyday life, personal challenges, and general questions.
- **Emotion Detection:** Identifies common emotional signals such as sadness, happiness, stress, anger, anxiety, loneliness, and confusion to help tailor responses.
- **Female AI Voice Interaction:** Hear AI-generated responses through a friendly, female-sounding voice powered by Sarvam AI.
- **Voice Input:** Speak naturally and convert voice into text for conversational interaction.
- **Emotional Support:** Share feelings, discuss difficult situations, and receive empathetic, practical suggestions without judgment.
- **General Subject Assistance:** Ask questions about Mathematics, Science, History, Geography, English, Computer Science, Python, SQL, and other subjects.
- **Motivational Conversations:** Receive encouraging thoughts, positive messages, and supportive suggestions.
- **Hindi & English Support:** Communicate in Hindi, English, or Hinglish.
- **Personalized Assistant Name:** Interact with the assistant using a preferred name, such as Jyoti or Priya.
- **Chat History:** Store and retrieve conversations using Supabase.
- **Daily Routine Support:** Discuss study schedules, daily activities, and personal goals.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and user interface |
| Google Gemini API | AI-powered conversational response generation |
| Sarvam AI | Speech-to-text and text-to-speech |
| Supabase | Database and user authentication |
| PostgreSQL | Relational database |
| python-dotenv | Local environment variable management |
| Streamlit Secrets | Secure cloud configuration |

## 🏗️ Project Architecture

Saathi AI follows a modular architecture that separates the user interface, AI response generation, emotion detection, voice processing, and database operations.

### How Does Saathi AI Work?

**1. User Registration and Login**

Users create an account or log in to access the application. Supabase Authentication manages user accounts and sessions.

**2. User Interaction**

After logging in, users can type a message or provide voice input through the Streamlit interface.

**3. Voice-to-Text Conversion**

When users speak, Sarvam AI Speech-to-Text converts their audio into text so the application can process their message.

**4. Emotion Detection**

The emotion detection module analyzes the user's message and identifies possible emotional signals using Python-based logic.

For example:
- "I am feeling sad" → Sad
- "I am very happy today" → Happy
- "I am worried about my future" → Anxious

**5. AI Response Generation**

The detected emotion, user message, and relevant conversation context are passed to Google Gemini API.

Gemini generates a natural, context-aware response based on the conversation.

**6. Voice Response Generation**

The generated text response is passed to Sarvam AI Text-to-Speech, which converts it into spoken audio using a selected female-sounding voice.

**7. Database Integration**

Supabase stores relevant user information, chat history, and routine data according to the application's database design.

**8. Response Display**

Streamlit displays the AI-generated response and, when voice interaction is enabled, plays the generated audio.

## 🔄 Application Workflow

```text
             User Opens Saathi AI
                      |
                      v
             Register / Login
                      |
                      v
             Supabase Authentication
                      |
                      v
                Chat Interface
                      |
             -------------------
             |                 |
             v                 v
         Text Input        Voice Input
             |                 |
             |                 v
             |           Sarvam STT
             |                 |
             ---------+---------
                      |
                      v
              Emotion Detection
                      |
                      v
              Conversation Context
                      |
                      v
                Gemini API
                      |
                      v
               AI Response
                      |
             -------------------
             |                 |
             v                 v
         Display Text      Sarvam TTS
                               |
                               v
                         Audio Response
                      |
                      v
                 Supabase Database
```

## 🧠 Understanding the AI Components

### 1. Google Gemini API

Google Gemini is the primary conversational intelligence behind Saathi AI.

Its responsibilities include:

- Understanding natural-language messages.
- Generating conversational responses.
- Responding to educational and technical questions.
- Providing supportive suggestions.
- Maintaining relevant conversation context.

### 2. Sarvam AI

Sarvam AI provides voice-processing capabilities.

**Speech-to-Text (STT):**

Converts the user's spoken message into text.

**Text-to-Speech (TTS):**

Converts Gemini's generated response into audio using a selected female-sounding voice.

This enables users to interact through both text and voice.

### 3. Emotion Detection

The emotion detection module uses Python-based conditional logic to identify common emotional signals from user messages.

For example:

```python
def detect_emotion(message):

    text = message.lower()

    if any(word in text for word in ["sad", "unhappy", "upset"]):
        return "sad"

    elif any(word in text for word in ["happy", "excited", "joy"]):
        return "happy"

    elif any(word in text for word in ["stress", "pressure", "worried"]):
        return "stressed"

    else:
        return "neutral"
```

The detected emotion helps Gemini understand the conversational context and respond appropriately.

**Note:** Emotion detection is a basic text-based feature, not a clinical or psychological assessment.

### 4. Supabase Database

Supabase provides backend database and authentication services.

It can be used to manage:

- User registration and authentication.
- User profiles.
- Conversation history.
- Daily routine information.
- User-specific application data.

PostgreSQL powers the relational database, while Row Level Security (RLS) helps restrict access to user-specific records.

## 📂 Project Structure

```text
Saathi-AI/
│
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml
│
├── engines/
│   ├── __init__.py
│   ├── gemini_engine.py
│   └── emotion_engine.py
│
├── voice/
│   ├── __init__.py
│   └── sarvam_voice.py
│
├── database/
│   ├── __init__.py
│   └── supabase_client.py
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

*Note: Update the structure if your actual repository contains additional or differently named files.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Saathi-AI.git
```

### 2. Navigate to the Project

```bash
cd Saathi-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model

SARVAM_API_KEY=your_sarvam_api_key

SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_KEY=your_supabase_publishable_key
```

Alternatively, configure the same settings in `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
GEMINI_MODEL = "your_supported_gemini_model"

SARVAM_API_KEY = "your_sarvam_api_key"

SUPABASE_URL = "https://your-project-id.supabase.co"
SUPABASE_KEY = "your_supabase_publishable_key"
```

Never commit actual API keys or secrets to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 💡 How to Use Saathi AI

1. Open the Saathi AI live application.
2. Register using your account details.
3. Log in to access the chat interface.
4. Choose your preferred assistant name and language, if available.
5. Type a message or use voice input.
6. Share your feelings or ask questions about everyday life.
7. Ask academic, programming, or technical questions.
8. Receive AI-generated text and voice responses.
9. Continue conversations and access saved chat history.

## 🎯 Use Cases

- **Emotional Conversations:** Users can express their feelings and discuss everyday challenges.
- **Study Assistance:** Students can ask questions about different academic subjects.
- **Programming Support:** Users can learn Python, SQL, and other technical concepts.
- **Motivation:** Users can receive encouraging messages and practical suggestions.
- **Daily Planning:** Users can discuss study routines and personal goals.
- **Voice-Based Interaction:** Users can communicate without typing every message.

## 🔐 Security and Privacy

- API keys are managed using environment variables and Streamlit Secrets.
- `.env` and `.streamlit/secrets.toml` should not be committed to GitHub.
- Supabase Authentication manages user access.
- Row Level Security should be enabled for private user records.
- Users should be informed about how their conversations are stored and processed.
- Avoid sharing sensitive personal information with third-party AI services.

**Important:** Saathi AI is an AI companion, not a human partner, therapist, or emergency service. It can offer general supportive conversation and educational assistance, but it cannot replace trusted people or professional help.

## 🔮 Future Enhancements

- Improved emotion detection using advanced NLP models.
- More natural multilingual voice conversations.
- Personalized conversation memory with user consent.
- Downloadable chat history.
- Customizable AI voice and assistant personalities.
- Daily reminders and routine notifications.
- Improved educational assistance.
- Better conversation context management.
- Enhanced privacy controls and user data management.

## 👨‍💻 Author

**Vinay Kumar Maurya**

**Project:** Saathi AI

**Technologies:** Python | Streamlit | Google Gemini API | Sarvam AI | Supabase | PostgreSQL

---

⭐ If you find Saathi AI interesting, consider giving the GitHub repository a star!
