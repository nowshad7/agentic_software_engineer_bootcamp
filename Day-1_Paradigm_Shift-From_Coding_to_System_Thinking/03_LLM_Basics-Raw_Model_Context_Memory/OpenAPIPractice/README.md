# OpenAI Chat Practice (PHP, terminal)

A PHP 8.4 terminal port of the Python chat app in the parent folder.

## Requirements

- PHP 8.4 with the `curl` extension (`php -m | grep curl`)

## Setup

The key lives in the `.env` file in this folder:

```
OPENAI_API_KEY=your-key-here
# optional
OPENAI_MODEL=gpt-4o-mini
```

Values already set in the shell win over `.env`.

## Run

```bash
php chat_cli.php
```

Type `exit` or `quit` to leave.

## Files

- `ChatSession.php`: `ChatSession` class. It reads `.env`, keeps the history, and calls the OpenAI Chat Completions API with cURL.
- `chat_cli.php`: terminal chat loop.
