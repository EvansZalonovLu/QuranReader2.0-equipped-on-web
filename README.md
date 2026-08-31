# QuranReader 2.0 (Web)
![Uploading 2a84170ad88a54369b68a544fe21b86e.png…]()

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

### 📁 Project Structure

```
QuranReader2.0-equipped-on-web/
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
    └── manage.py
```

### 🚀 Quick Start

1. Clone the repository

```bash
git clone https://github.com/EvansZalonovLu/QuranReader2.0-equipped-on-web.git
cd QuranReader2.0-equipped-on-web/ai
```

2. Create a virtual environment and install dependencies

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install django openai
```

> Note: The DeepSeek API Key is currently hardcoded in `views.py`. It is strongly recommended to load it from an environment variable.

3. Configure the API Key (recommended)

In `home/views.py`, change:

```python
client = OpenAI(
    api_key="sk-xxxxxxxxxxxxxxxx",
    base_url="https://api.deepseek.com"
)
```

to:

```python
import os
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
```

Then set the environment variable:

```bash
export DEEPSEEK_API_KEY="your-deepseek-api-key"
```

4. Run the project

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

### 📝 How to Use

1. Enter a question related to the Quran in the input box (Chinese is preferred)
2. Click **Submit**
3. The system will:
   - Search relevant verses in `quran.txt`
   - Send the context to DeepSeek
   - Return an explanation based on Islamic values

### ⚠️ Notes

1. **API Key Security**  
   The API Key is currently hardcoded. Please move it to an environment variable and never commit the real key to GitHub.

2. **Answer Quality**  
   Quality depends on the retrieved verses and DeepSeek’s understanding. The current search is simple keyword matching; vector search (RAG) can be added later.

3. **Language**  
   The interface and prompts are primarily in Chinese.

### 🔮 Future Improvements

- [ ] Move API Key to environment variables
- [ ] Upgrade search to vector database / embeddings
- [ ] Support Arabic text + multiple translations
- [ ] Add Surah/Ayah navigation
- [ ] Voice input / text-to-speech
- [ ] Deploy to cloud (Railway, Render, etc.)

### 📄 License

This project is for learning and personal use only.  
The Quran text copyright belongs to the original publisher.

### 🙏 Acknowledgments

- Chinese translation of the Quran: Professor Ma Jian
- King Fahd Complex for the Printing of the Holy Quran
- DeepSeek
- Django & Bootstrap

---

## 中文

### ✨ 功能特点

- 📖 内置完整《古兰经》中文译本（马坚译本，法赫德国王古兰经印制厂版本）
- 🔍 基于关键词的经文检索
- 🤖 使用 DeepSeek AI 生成符合伊斯兰价值观的解释与回答
- 🌐 简洁的 Web 界面（Bootstrap 5）
- 📱 支持电脑与手机浏览器访问

### 🛠️ 技术栈

| 技术            | 说明                     |
|-----------------|--------------------------|
| Django 5.2      | Web 框架                 |
| DeepSeek API    | AI 问答（OpenAI 兼容接口）|
| Bootstrap 5     | 前端样式                 |
| SQLite          | 数据库（当前几乎未使用） |

### 📁 项目结构

```
QuranReader2.0-equipped-on-web/
└── ai/                          # Django 项目根目录
    ├── ai/                      # 项目配置
    │   ├── settings.py
    │   ├── urls.py
    │   └── ...
    ├── home/                    # 主应用
    │   ├── views.py             # 核心逻辑（检索 + AI 调用）
    │   ├── quran.txt            # 《古兰经》中文译本
    │   ├── templates/
    │   │   └── home.html
    │   └── ...
    ├── templates/
    │   └── base.html            # 基础模板
    ├── db.sqlite3
    └── manage.py
```

### 🚀 快速开始

1. 克隆仓库

```bash
git clone https://github.com/EvansZalonovLu/QuranReader2.0-equipped-on-web.git
cd QuranReader2.0-equipped-on-web/ai
```

2. 创建虚拟环境并安装依赖

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install django openai
```

> 注意：`views.py` 中目前硬编码了 DeepSeek API Key，建议改为从环境变量读取。

3. 配置 API Key（推荐）

打开 `home/views.py`，将：

```python
client = OpenAI(
    api_key="sk-xxxxxxxxxxxxxxxx",
    base_url="https://api.deepseek.com"
)
```

修改为：

```python
import os
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
```

然后设置环境变量：

```bash
export DEEPSEEK_API_KEY="你的DeepSeek API Key"
```

4. 运行项目

```bash
python manage.py runserver
```

浏览器访问：http://127.0.0.1:8000/

### 📝 使用说明

1. 在输入框中输入与《古兰经》相关的问题（中文）
2. 点击「提交处理」
3. 系统会：
   - 在 `quran.txt` 中检索相关经文
   - 将相关内容发送给 DeepSeek
   - 返回基于伊斯兰价值观的解释

### ⚠️ 注意事项

1. **API Key 安全**  
   当前代码中 API Key 是明文写在 `views.py` 里的，请务必改为环境变量，不要把真实 Key 提交到 GitHub。

2. **回答质量**  
   回答质量取决于检索到的经文质量和 DeepSeek 的理解能力。目前的检索是简单的关键词匹配，后续可以升级为向量检索（RAG）。

3. **语言**  
   当前界面和提示词以中文为主，适合中文用户。

### 🔮 后续可优化方向

- [ ] 将 API Key 改为环境变量
- [ ] 升级检索方式（向量数据库 / Embedding）
- [ ] 支持阿拉伯语原文 + 多语言译本
- [ ] 增加章节/节号定位功能
- [ ] 支持语音输入/朗读
- [ ] 部署到云服务器（如 Railway、Render、阿里云等）

### 📄 许可证

本项目仅供学习与个人使用。  
《古兰经》文本版权归原出版机构所有。

### 🙏 致谢

- 《古兰经》中文译本：马坚教授 译
- 法赫德国王古兰经印制厂
- DeepSeek
- Django & Bootstrap

---

## العربية

### ✨ المميزات

- 📖 ترجمة صينية كاملة للقرآن الكريم (ترجمة ما جيان، مجمع الملك فهد لطباعة المصحف الشريف)
- 🔍 بحث بالكلمات المفتاحية في الآيات
- 🤖 توليد إجابات بواسطة DeepSeek AI وفق القيم الإسلامية
- 🌐 واجهة ويب نظيفة (Bootstrap 5)
- 📱 يعمل على أجهزة الكمبيوتر والجوال

### 🛠️ التقنيات المستخدمة

| التقنية          | الوصف                        |
|------------------|------------------------------|
| Django 5.2       | إطار عمل الويب               |
| DeepSeek API     | الذكاء الاصطناعي (متوافق مع OpenAI) |
| Bootstrap 5      | تصميم الواجهة                |
| SQLite           | قاعدة البيانات (غير مستخدمة حالياً) |

### 📁 هيكل المشروع

```
QuranReader2.0-equipped-on-web/
└── ai/                          # جذر مشروع Django
    ├── ai/                      # إعدادات المشروع
    │   ├── settings.py
    │   ├── urls.py
    │   └── ...
    ├── home/                    # التطبيق الرئيسي
    │   ├── views.py             # المنطق الأساسي (البحث + الذكاء الاصطناعي)
    │   ├── quran.txt            # نص القرآن بالصينية
    │   ├── templates/
    │   │   └── home.html
    │   └── ...
    ├── templates/
    │   └── base.html            # القالب الأساسي
    ├── db.sqlite3
    └── manage.py
```

### 🚀 البدء السريع

1. استنساخ المستودع

```bash
git clone https://github.com/EvansZalonovLu/QuranReader2.0-equipped-on-web.git
cd QuranReader2.0-equipped-on-web/ai
```

2. إنشاء بيئة افتراضية وتثبيت المتطلبات

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install django openai
```

> ملاحظة: مفتاح DeepSeek API مكتوب حالياً بشكل ثابت في `views.py`. يُفضل تحميله من متغير بيئة.

3. إعداد مفتاح API (مستحسن)

في ملف `home/views.py`، غيّر:

```python
client = OpenAI(
    api_key="sk-xxxxxxxxxxxxxxxx",
    base_url="https://api.deepseek.com"
)
```

إلى:

```python
import os
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
```

ثم عيّن متغير البيئة:

```bash
export DEEPSEEK_API_KEY="مفتاح-DeepSeek-الخاص-بك"
```

4. تشغيل المشروع

```bash
python manage.py runserver
```

افتح المتصفح على: http://127.0.0.1:8000/

### 📝 طريقة الاستخدام

1. أدخل سؤالاً متعلقاً بالقرآن الكريم في مربع الإدخال (يفضل الصينية حالياً)
2. اضغط على زر الإرسال
3. سيقوم النظام بـ:
   - البحث عن الآيات ذات الصلة في `quran.txt`
   - إرسال السياق إلى DeepSeek
   - إرجاع تفسير مبني على القيم الإسلامية

### ⚠️ ملاحظات

1. **أمان مفتاح API**  
   المفتاح مكتوب حالياً بشكل ثابت. يرجى نقله إلى متغير بيئة وعدم رفع المفتاح الحقيقي إلى GitHub.

2. **جودة الإجابات**  
   تعتمد على جودة الآيات المسترجعة وفهم DeepSeek. البحث الحالي بسيط (كلمات مفتاحية)، ويمكن تطويره لاحقاً إلى بحث متجهي (RAG).

3. **اللغة**  
   الواجهة والرسائل حالياً بالصينية بشكل أساسي.

### 🔮 تحسينات مستقبلية

- [ ] نقل مفتاح API إلى متغيرات البيئة
- [ ] تطوير البحث باستخدام قواعد بيانات متجهية / Embeddings
- [ ] دعم النص العربي الأصلي + ترجمات متعددة
- [ ] إضافة التنقل بين السور والآيات
- [ ] دعم الإدخال الصوتي / تحويل النص إلى كلام
- [ ] النشر على السحابة (Railway، Render، إلخ)

### 📄 الترخيص

هذا المشروع مخصص للتعلم والاستخدام الشخصي فقط.  
حقوق نص القرآن تعود إلى الجهة الناشرة الأصلية.

### 🙏 شكر وتقدير

- الترجمة الصينية للقرآن: الأستاذ ما جيان
- مجمع الملك فهد لطباعة المصحف الشريف
- DeepSeek
- Django و Bootstrap

---

## Bahasa Melayu

### ✨ Ciri-ciri

- 📖 Terjemahan lengkap Al-Quran dalam bahasa Cina (terjemahan Ma Jian, King Fahd Complex for the Printing of the Holy Quran)
- 🔍 Carian ayat berdasarkan kata kunci
- 🤖 DeepSeek AI menjana jawapan berpandukan nilai-nilai Islam
- 🌐 Antara muka web yang bersih (Bootstrap 5)
- 📱 Berfungsi di komputer dan telefon bimbit

### 🛠️ Teknologi yang Digunakan

| Teknologi        | Keterangan                   |
|------------------|------------------------------|
| Django 5.2       | Rangka kerja web             |
| DeepSeek API     | AI Soal Jawab (serasi OpenAI)|
| Bootstrap 5      | Reka bentuk frontend         |
| SQLite           | Pangkalan data (belum digunakan) |

### 📁 Struktur Projek

```
QuranReader2.0-equipped-on-web/
└── ai/                          # Akar projek Django
    ├── ai/                      # Tetapan projek
    │   ├── settings.py
    │   ├── urls.py
    │   └── ...
    ├── home/                    # Aplikasi utama
    │   ├── views.py             # Logik teras (carian + AI)
    │   ├── quran.txt            # Teks Al-Quran dalam bahasa Cina
    │   ├── templates/
    │   │   └── home.html
    │   └── ...
    ├── templates/
    │   └── base.html            # Templat asas
    ├── db.sqlite3
    └── manage.py
```

### 🚀 Panduan Pantas

1. Klon repositori

```bash
git clone https://github.com/EvansZalonovLu/QuranReader2.0-equipped-on-web.git
cd QuranReader2.0-equipped-on-web/ai
```

2. Cipta persekitaran maya dan pasang kebergantungan

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install django openai
```

> Nota: Kunci API DeepSeek kini ditulis secara hardcode dalam `views.py`. Disyorkan untuk memuatkannya dari pembolehubah persekitaran.

3. Konfigurasikan Kunci API (disyorkan)

Dalam `home/views.py`, tukar:

```python
client = OpenAI(
    api_key="sk-xxxxxxxxxxxxxxxx",
    base_url="https://api.deepseek.com"
)
```

kepada:

```python
import os
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
```

Kemudian tetapkan pembolehubah persekitaran:

```bash
export DEEPSEEK_API_KEY="kunci-api-deepseek-anda"
```

4. Jalankan projek

```bash
python manage.py runserver
```

Buka pelayar ke: http://127.0.0.1:8000/

### 📝 Cara Penggunaan

1. Masukkan soalan berkaitan Al-Quran dalam kotak input (bahasa Cina lebih digalakkan buat masa ini)
2. Klik butang hantar
3. Sistem akan:
   - Mencari ayat yang relevan dalam `quran.txt`
   - Menghantar konteks kepada DeepSeek
   - Mengembalikan penjelasan berdasarkan nilai-nilai Islam

### ⚠️ Nota Penting

1. **Keselamatan Kunci API**  
   Kunci API kini ditulis secara hardcode. Sila pindahkan ke pembolehubah persekitaran dan jangan commit kunci sebenar ke GitHub.

2. **Kualiti Jawapan**  
   Bergantung pada ayat yang ditemui dan pemahaman DeepSeek. Carian semasa adalah padanan kata kunci mudah; boleh dinaik taraf kepada carian vektor (RAG) kemudian.

3. **Bahasa**  
   Antara muka dan arahan kini terutamanya dalam bahasa Cina.

### 🔮 Penambahbaikan Masa Depan

- [ ] Pindahkan Kunci API ke pembolehubah persekitaran
- [ ] Naik taraf carian kepada pangkalan data vektor / embeddings
- [ ] Sokongan teks Arab asal + pelbagai terjemahan
- [ ] Tambah navigasi Surah/Ayat
- [ ] Sokongan input suara / teks-ke-suara
- [ ] Deploy ke awan (Railway, Render, dll.)

### 📄 Lesen

Projek ini hanya untuk pembelajaran dan penggunaan peribadi.  
Hak cipta teks Al-Quran adalah milik penerbit asal.

### 🙏 Penghargaan

- Terjemahan Cina Al-Quran: Profesor Ma Jian
- King Fahd Complex for the Printing of the Holy Quran
- DeepSeek
- Django & Bootstrap

---

**السلام عليكم**  
Welcome to QuranReader 2.0  
欢迎使用 QuranReader 2.0  
Selamat datang ke QuranReader 2.0
```
