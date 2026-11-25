# File Manager Agent CLI (PHP)

A terminal agent that turns plain-English requests into disk commands. It can list, read, create, write, copy, move, rename, delete, and search files and directories.

## Requirements

- PHP 8.4 with the `curl` extension (`php -m | grep curl`)

## Setup

Put your OpenAI key in the `.env` file in this folder:

```
OPENAI_API_KEY=your-key-here
# optional
OPENAI_MODEL=gpt-4o-mini
```

Values already set in the shell win over `.env`.

## Run

```bash
php agent.php
```

Type a request, for example `list the files in my Downloads folder`. The agent proposes one shell command and asks `Run it? [y/N]`. Only `y` runs it. Type `exit` or `quit` to leave.

## Safety

- Read every proposed command before you answer `y`. The model writes it, and it runs with your user's permissions.
- Answering anything other than `y` skips the command.
- The agent stops after 10 steps per request and truncates command output to 4000 characters.

## Files

- `agent.php`: the whole app. It loads `.env`, asks the model for a JSON command, shows it for approval, and runs it with `exec`.
- `.env`: your key. Keep it out of version control.
