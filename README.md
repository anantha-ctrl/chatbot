# Chatbot with Google Gemini AI

A simple Python chatbot using **Google’s Generative AI (Gemini 1.5-flash)**.
This chatbot allows you to interact with Google’s AI model via the command line. It supports multi-turn conversations and includes error handling.

---

## Features

* Chat with **Gemini AI** in real-time
* Multi-turn conversation support
* Automatic fallback for API key if environment variable is missing
* Friendly command-line interface
* Basic error handling for network/API issues

---

## Prerequisites

* Python 3.10+
* pip
* Google Generative AI API Key (Gemini API access)

---

## Installation

1. **Clone the project**

```bash
git clone https://github.com/yourusername/chatbot-gemini.git
cd chatbot-gemini
```

2. **Create and activate a virtual environment**

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set your API key** (recommended)

```powershell
# Windows PowerShell
setx GOOGLE_API_KEY "YOUR_API_KEY_HERE"
```

```bash
# Mac/Linux
export GOOGLE_API_KEY="YOUR_API_KEY_HERE"
```

> ⚠️ If the environment variable is not set, the chatbot will use the fallback key in `app.py` (not recommended for production).

---

## Usage

Run the chatbot:

```bash
python app.py
```

You will see:

```
🤖 Chat with Gemini! (type 'exit' to quit)
You:
```

Type your message and press Enter. To exit the chat, type:

```
exit
```

or

```
quit
```

---

## Dependencies

* `google-generativeai` – Official Python SDK for Google Generative AI
* `os` – Standard library for environment variables

**Example `requirements.txt`:**

```
google-generativeai>=0.26.0
```

---

## Notes

* Always **keep your API key secret**. Use environment variables instead of hardcoding.
* Supported model in this project: `gemini-1.5-flash`.
* Multi-turn conversation is handled automatically by the SDK.

---

## Troubleshooting

1. **ModuleNotFoundError: No module named 'google'**

   ```bash
   pip install google-generativeai
   ```

2. **Invalid model name**
   Ensure you are using a valid Gemini model name:

   * `gemini-1.5-flash`
   * `gemini-1.5-pro`
   * `gemini-1.0-pro`

3. **API key not found**
   Set the `GOOGLE_API_KEY` environment variable or add a fallback key in `app.py`.

---

## License

MIT License

---
