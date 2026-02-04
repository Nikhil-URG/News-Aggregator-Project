# 📰 AI News Summarizer

Transform hours of reading into minutes with AI-powered news summarization. This application fetches news articles on any topic and uses advanced language models to generate comprehensive, easy-to-read summaries.

![Dashboard](images/Screenshot%202026-02-04%20at%2010.19.14.png)

## ✨ Features

- **🔍 Smart Search**: Search for news on any topic using NewsAPI
- **📝 AI Summarization**: Generate comprehensive summaries using LLMs (Ollama, OpenAI, Google Gemini)
- **⚡ Fast Processing**: Get summaries in minutes, not hours
- **💾 Downloadable Summaries**: Save your summaries as text files
- **🎨 Beautiful UI**: Modern dark theme with smooth animations
- **📱 Responsive Design**: Works on desktop and mobile

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/Nikhil-URG/News_Aggregator_project.git
cd News_Aggregator_project

# Install dependencies
pip install -r requirements.txt

# Start the app
streamlit run app.py
```

## 📋 Prerequisites

- Python 3.8+
- [Ollama](https://ollama.com/) for local LLM (optional, for free summarization)
- NewsAPI key (get one at [newsapi.org](https://newsapi.org))

## ⚙️ Configuration

Create a `.env` file in the project root:

```bash
# For Ollama (local, free)
LLM_PROVIDER=ollama

# For OpenAI (requires API key)
LLM_PROVIDER=openai
OPENAI_API_KEY=your_key_here

# For Google Gemini (requires API key)
LLM_PROVIDER=google
GOOGLE_API_KEY=your_key_here

# NewsAPI Key (required)
NEWSAPI_KEY=your_newsapi_key_here
```

## 🛠️ Tech Stack

### Frontend
- **Streamlit** - Modern web framework for data apps
- **Custom CSS** - Glassmorphism, animations, gradient backgrounds

### Backend
- **Python** - Core language
- **LangChain** - LLM orchestration and chains
- **LangChain Core** - Document processing and prompts

### AI/ML
- **Ollama** - Local LLM inference (Llama 3.2, Mistral)
- **OpenAI GPT** - Cloud LLM (optional)
- **Google Gemini** - Cloud LLM (optional)

### Data Sources
- **NewsAPI** - Real-time news from thousands of sources
- **RSS Feeds** - Direct feed integration

## 📁 Project Structure

```
News_Aggregator_project/
├── app.py                  # Streamlit frontend
├── News_fetcher.py         # News API integration
├── Articles_Summarizer.py  # LLM summarization
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables
├── README.md             # This file
├── images/               # Screenshots
│   ├── Screenshot 2026-02-04 at 10.17.25.png
│   └── Screenshot 2026-02-04 at 10.19.14.png
└── specs/                # Specifications
```

## 💻 Usage

1. **Launch the app**: `streamlit run app.py`
2. **Enter a search query**: Type any topic (AI, Sports, Politics, etc.)
3. **Set article count**: Choose how many articles to fetch
4. **Click "Fetch & Summarize"**: Watch the progress bars
5. **View your summary**: Read and download the AI-generated summary

![Search Interface](images/Screenshot%202026-02-04%20at%2010.17.25.png)

## 🔧 How It Works

### 1. News Fetching
```
User Query → NewsAPI → Parse Articles → Save Descriptions
```

### 2. Summarization Pipeline
```
Descriptions → LLM (Ollama/OpenAI/Gemini) → Comprehensive Summary
```

### 3. Output
- Display on screen
- Download as text file
- View previous summaries

## 🎯 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Beautiful Streamlit UI with animations |
| `News_fetcher.py` | Fetch news from NewsAPI |
| `Articles_Summarizer.py` | Generate AI summaries |
| `requirements.txt` | Python dependencies |

## 📦 Dependencies

```
streamlit>=1.28.0
langchain>=0.1.0
langchain-core>=0.1.0
langchain-openai>=0.1.0
langchain-google-genai>=0.0.6
langchain-community>=0.0.0
requests>=2.31.0
python-dotenv>=1.0.0
```

## 🔒 API Keys

This project uses free/public APIs where possible:

- **NewsAPI**: Free tier available (limited requests)
- **Ollama**: Completely free, runs locally
- **OpenAI/Google**: Paid APIs (optional)

## 📄 License

MIT License - feel free to use this project for learning and personal use.

## 🙏 Acknowledgments

- [NewsAPI](https://newsapi.org) for providing news data
- [Ollama](https://ollama.com) for free local LLM inference
- [LangChain](https://python.langchain.com) for LLM orchestration
- [Streamlit](https://streamlit.io) for the beautiful frontend

---
