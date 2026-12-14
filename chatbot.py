"""A terminal chatbot that uses the Groq API."""

import os

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, AuthenticationError, OpenAI

GROQ_BASE_URL = "https://api.groq.com/openai/v1"


def get_config():
    """Load the Groq API key and model name from the .env file."""
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model = os.getenv("GROQ_MODEL", "").strip()

    if not api_key or api_key == "your_groq_api_key":
        print("Chatbot: GROQ_API_KEY is missing. Add your Groq API key to the .env file.")
        return None, None

    if not model:
        print("Chatbot: GROQ_MODEL is missing. Add a Groq model name to the .env file.")
        return None, None

    return api_key, model


def create_client(api_key):
    """Create an OpenAI-compatible client that sends requests to Groq."""
    return OpenAI(
        api_key=api_key,
        base_url=GROQ_BASE_URL,
        timeout=120.0,
    )


def get_user_name():
    """Ask for the user's name until a non-blank name is entered."""
    while True:
        name = input("Please enter your name: ").strip()

        if name:
            return name

        print("Chatbot: Please enter a valid name.")


def get_groq_reply(client, model, messages):
    """Send the conversation history to Groq and return its reply."""
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
        )
        reply = response.choices[0].message.content

        if not reply:
            print("Chatbot: The API returned an empty response. Please try again.")
            return None

        return reply.strip()

    except AuthenticationError:
        print("Chatbot: Authentication failed. Check GROQ_API_KEY in the .env file.")
    except APIConnectionError:
        print("Chatbot: Could not connect to Groq. Check your internet connection and try again.")
    except APIStatusError as error:
        error_message = str(error.body).lower()

        if isinstance(error.body, dict):
            detail = error.body.get("error", error.body)
            if isinstance(detail, dict):
                error_message = str(detail.get("message", "")).lower()
            else:
                error_message = str(detail).lower()

        if "api key" in error_message:
            print("Chatbot: Authentication failed. Check GROQ_API_KEY in the .env file.")
        elif error.status_code in (400, 403, 404):
            print(
                "Chatbot: The request was rejected. Check that GROQ_MODEL "
                "in the .env file is available to your account."
            )
        else:
            print(f"Chatbot: Groq API error (status {error.status_code}). Please try again.")
    except Exception:
        print("Chatbot: An unexpected error occurred while contacting Groq. Please try again.")

    return None


def main():
    """Run the chatbot until the user types exit."""
    print("Welcome to the AI-Powered Chatbot!")

    api_key, model = get_config()
    if not api_key:
        return

    client = create_client(api_key)

    name = get_user_name()
    print(f"Chatbot: Hello {name}! How can I help you?")

    messages = [
        {
            "role": "system",
            "content": (
                f"You are a helpful and friendly AI chatbot talking to {name}. "
                "Keep your answers clear and concise."
            ),
        }
    ]

    while True:
        user_message = input("You: ").strip()

        if not user_message:
            print("Chatbot: Please enter a message.")
            continue

        if user_message.lower() == "exit":
            print("Chatbot: Goodbye! Have a nice day.")
            break

        messages.append({"role": "user", "content": user_message})
        reply = get_groq_reply(client, model, messages)

        if reply is None:
            messages.pop()
            continue

        print(f"Chatbot: {reply}")
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
