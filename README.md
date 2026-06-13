# wordpres chat

A lightweight chat interface integrating OpenAI's API for conversational AI, implemented with Flask backend and a simple HTML-based frontend.

## Overview

This project offers a minimalistic chatbot application that interacts with OpenAI's assistant through their beta threads API. It provides a Flask-based backend server to handle API requests and a single-page frontend enabling users to send messages and receive AI-generated responses. The system maintains conversational thread state, ensures asynchronous processing of assistant runs, and cleans assistant replies before returning them to users.

## Features

- REST API endpoint to send chat messages and receive assistant responses.
- Session/thread management via OpenAI beta threads API.
- Frontend chat UI with chat log display and user input.
- Flask backend with Cross-Origin Resource Sharing (CORS) enabled.
- Message cleaning to remove unwanted file reference tags in assistant replies.

## Tech Stack

- Python 3
- Flask (web framework)
- Flask-CORS (handle CORS policies)
- OpenAI Python SDK (beta threads API)
- HTML, CSS, and JavaScript (frontend)
- instagrapi (utility for Instagram interaction, included but unrelated to main chat functionality)

## Folder Structure

- `app.py` – Main Flask backend application handling chat API requests.
- `index.html` – Frontend webpage with embedded CSS and JavaScript for the chat interface.
- `insta.py` – Instagram client login script (appears auxiliary to chat functionality).
- `requirements.txt` – Python dependencies list.
- `website_data.txt` – Text file containing health and wellness program data (likely for context or reference).

## Setup

1. Clone the repository.
2. Ensure Python 3 is installed.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set your OpenAI API key securely in `app.py` (replace placeholder).
5. (Optional) Configure Instagram credentials in `insta.py` if Instagram integration is needed.

## Usage

1. Start the Flask server:
   ```bash
   python app.py
   ```
2. Open `index.html` in a modern web browser.
3. Use the input box to type questions or messages and send them.
4. The application communicates with the Flask backend, which forwards requests to the OpenAI assistant and returns answers displayed in the chat interface.

## Status

This project is under active development. Some parts (e.g., Instagram login script) are additional utilities and may not be fully integrated with the main chat application.