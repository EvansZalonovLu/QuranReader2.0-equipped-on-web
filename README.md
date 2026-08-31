# QuranReader 2.0 (Web)

A web-based intelligent Quran Q&A assistant powered by **Django + DeepSeek AI**.

Users can ask questions related to the Quran. The system searches the Chinese translation of the Quran for relevant verses, then uses DeepSeek to generate explanations based on Islamic values.

> The project code is located in the `ai/` folder.

---

## English

### ✨ Features

- 📖 Built-in complete Chinese translation of the Quran (Ma Jian translation, King Fahd Complex for the Printing of the Holy Quran)
- 🔍 Keyword-based verse retrieval
- 🤖 DeepSeek AI generates answers guided by Islamic values
- 🌐 Clean web interface (Bootstrap 5)
- 📱 Works on desktop and mobile browsers

### 🛠️ Tech Stack

| Technology       | Description                  |
|------------------|------------------------------|
| Django 5.2       | Web framework                |
| DeepSeek API     | AI Q&A (OpenAI-compatible)   |
| Bootstrap 5      | Frontend styling             |
| SQLite           | Database (currently unused)  |

### 📁 Project StructureQuranReader2.0-equipped-on-web/
└── ai/                          # Django project root
├── ai/                      # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── home/                    # Main app
│   ├── views.py             # Core logic (search + AI)
│   ├── quran.txt            # Chinese Quran text
│   ├── templates/
│   │   └── home.html
│   └── ...
├── templates/
│   └── base.html            # Base template
├── db.sqlite3
└── manage.pytext### 🚀 Quick Start

1. Clone the repository

```bash
git clone https://github.com/EvansZalonovLu/QuranReader2.0-equipped-on-web.git
cd QuranReader2.0-equipped-on-web/ai
Create a virtual environment and install dependencies
Bashpython -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install django openaiNote: The DeepSeek API Key is currently hardcoded in views.py. It is strongly recommended to load it from an environment variable.
Configure the API Key (recommended)
In home/views.py, change:Pythonclient = OpenAI(
    api_key="sk-xxxxxxxxxxxxxxxx",
    base_url="https://api.deepseek.com"
)to:Pythonimport os
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)Then set the environment variable:Bashexport DEEPSEEK_API_KEY="your-deepseek-api-key"
Run the project
Bashpython manage.py runserverOpen http://127.0.0.1:8000/ in your browser.📝 How to Use
Enter a question related to the Quran in the input box (Chinese is preferred)
Click Submit
The system will:
Search relevant verses in quran.txt
Send the context to DeepSeek
Return an explanation based on Islamic values

⚠️ Notes
API Key Security
The API Key is currently hardcoded. Please move it to an environment variable and never commit the real key to GitHub.
Answer Quality
Quality depends on the retrieved verses and DeepSeek’s understanding. The current search is simple keyword matching; vector search (RAG) can be added later.
Language
The interface and prompts are primarily in Chinese.
🔮 Future Improvements
 Move API Key to environment variables
 Upgrade search to vector database / embeddings
 Support Arabic text + multiple translations
 Add Surah/Ayah navigation
 Voice input / text-to-speech
 Deploy to cloud (Railway, Render, etc.)
📄 LicenseThis project is for learning and personal use only.

The Quran text copyright belongs to the original publisher.
🙏 Acknowledgments
Chinese translation of the Quran: Professor Ma Jian
King Fahd Complex for the Printing of the Holy Quran
DeepSeek
Django & Bootstrap
