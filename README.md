# AI-Powered Simple Chatbot using Python and Groq API

A terminal-based chatbot built with Python 3 and the Groq API. The chatbot uses the OpenAI-compatible Python SDK configured for Groq, keeps conversation history so earlier messages provide context, and handles blank inputs, API errors and connection failures.

## Project Objectives

- Build a simple conversational program that runs in the terminal.
- Connect Python to the Groq API through its OpenAI-compatible endpoint.
- Maintain conversation history for context-aware replies.
- Handle invalid input, API errors and connection failures gracefully.
- Keep API credentials out of the source code and out of Git.

## Features

- Displays a welcome message and greets the user by name.
- Accepts messages continuously until the user leaves.
- Sends the full conversation to Groq through the Chat Completions API.
- Displays dynamically generated Groq responses.
- Remembers earlier messages so follow-up questions have context.
- Handles blank names and blank messages.
- Supports `exit`, `EXIT`, `Exit` and other letter cases.
- Handles authentication errors, API errors and connection failures.
- Keeps the API key in a local `.env` file that is excluded from Git.

## Technologies Used

- Python 3
- Groq API
- OpenAI-compatible Python SDK (`openai`)
- `python-dotenv`
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
Simple-Python-Chatbot/
├── chatbot.py
├── README.md
├── requirements.txt
├── .gitignore
├── .env                  # Local only, ignored by Git
└── screenshots/
    └── output.png
```

## Setup

### 1. Create and activate a virtual environment

From the project folder on macOS or Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```bat
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies

macOS or Linux:

```bash
python3 -m pip install -r requirements.txt
```

Windows:

```bat
python -m pip install -r requirements.txt
```

The project uses only:

- `openai`
- `python-dotenv`

### 3. Obtain a Groq API key

1. Sign in to the [Groq Console](https://console.groq.com/).
2. Open the [API Keys](https://console.groq.com/keys) page.
3. Create a new API key.
4. Copy the key when it is shown and keep it private.

Groq API keys are different from keys issued by other providers, and those other keys will not work with the Groq endpoint. Never put the real key in `chatbot.py`, README.md, screenshots or GitHub.

### 4. Configure the `.env` file

Create or edit `.env` in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=qwen/qwen3.8-27b
```

Replace `your_groq_api_key` with your real Groq API key. `GROQ_MODEL` is the exact model ID available to your account.

The `.env` file is already listed in `.gitignore`, so Git ignores it.

### If the model is unavailable

The configured model is `qwen/qwen3.8-27b`. If your account does not have access to it, or the API reports a model error:

1. Open the [Groq Console](https://console.groq.com/) and sign in.
2. Open the Models page or the [Groq models documentation](https://console.groq.com/docs/models).
3. Find a chat model that your account can use.
4. Copy its exact model ID.
5. Set that ID as `GROQ_MODEL` in `.env`, for example:

   ```env
   GROQ_MODEL=an-available-groq-model-id
   ```

6. Save `.env` and restart the chatbot.

If the API rejects the model request, the chatbot prints a message reminding you to check `GROQ_MODEL`.

### 5. Run the chatbot

macOS or Linux:

```bash
python3 chatbot.py
```

Windows:

```bat
python chatbot.py
```

## How Python Communicates with Groq

1. `load_dotenv()` reads `GROQ_API_KEY` and `GROQ_MODEL` from `.env`.
2. The OpenAI SDK client is created with:

   ```python
   OpenAI(
       api_key=api_key,
       base_url="https://api.groq.com/openai/v1",
       timeout=120.0,
   )
   ```

   The `base_url` sends requests to Groq, not OpenAI.
3. The `messages` list stores the system prompt, every user message and every assistant reply.
4. `client.chat.completions.create(model=model, messages=messages)` sends the whole conversation to Groq using the Chat Completions API.
5. The reply is read from `response.choices[0].message.content`, displayed in the terminal and added to `messages` for the next turn.

## Sample Execution

```text
Welcome to the AI-Powered Chatbot!
Please enter your name: Manoj
Chatbot: Hello Manoj! How can I help you?
You: Hello
Chatbot: Hi Manoj! How can I help you today?
You: My favourite language is Python.
Chatbot: That's great! Python is a powerful and versatile language, perfect for everything from web development to data science. Is there a specific Python project you're working on, or a concept you'd like help with?
You: What is my favourite language?
Chatbot: Your favorite language is Python.
You: EXIT
Chatbot: Goodbye! Have a nice day.
```

Groq's actual responses vary. The screenshot below shows a sample successful run.

![Chatbot output](screenshots/output.png)

## Error Handling and Testing

- **Blank name or message:** the chatbot asks again or displays a reminder.
- **Uppercase/lowercase `exit`:** the comparison is case-insensitive.
- **Invalid API key:** the chatbot reports an authentication error without printing the key.
- **Connection failure:** the chatbot reports that it could not connect to Groq.
- **Unavailable model:** the chatbot reminds you to check `GROQ_MODEL`.
- **Failed request:** the failed user message is removed from history so the next request stays consistent.

Useful test flow:

```text
(blank name)
Manoj
(blank message)
Hello
My favourite language is Python.
What is my favourite language?
EXIT
```

## Git Security

`.gitignore` contains:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

After initializing Git, confirm that `.env` is ignored:

```bash
git check-ignore -v .env
```

The command should show the `.env` rule from `.gitignore`. Never commit or push `.env`.

## GitHub Repository

GitHub repository: `https://github.com/YOUR_USERNAME/Simple-Python-Chatbot`

Replace `YOUR_USERNAME` with your GitHub username after publishing the repository.
