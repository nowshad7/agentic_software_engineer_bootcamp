<?php

declare(strict_types=1);

const API_URL = 'https://api.openai.com/v1/chat/completions';
const DEFAULT_MODEL = 'gpt-4o-mini';
const MAX_STEPS_PER_REQUEST = 10;
const MAX_RESULT_LENGTH = 4000;

const SYSTEM_PROMPT = 'You are a disk operations agent on a ' . PHP_OS_FAMILY . ' machine. '
    . 'You can only work with files and directories: list, read, create, write, copy, move, rename, delete and search. '
    . 'Respond ONLY with a JSON object and no other text, in exactly this shape: '
    . '{"command": "<one shell command to run, or an empty string when no command is needed>", '
    . '"message": "<what the command will do, or your answer when no command is needed>"}. '
    . 'After a command runs you receive its output in a message starting with "result:". '
    . 'Use it to decide the next command, or answer the user with an empty command when the task is done. '
    . 'You may answer questions about files, directories and this conversation with an empty command. '
    . 'If a request is unrelated to disk operations, return an empty command and explain why in message.';

/**
 * Read KEY=VALUE lines from this folder's .env into the environment.
 * Like python-dotenv, values already set in the real environment win.
 */
function loadProjectEnv(string $path): void
{
    if (!is_file($path) || !is_readable($path)) {
        return;
    }

    foreach (file($path, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $line) {
        $line = trim($line);
        if ($line === '' || $line[0] === '#' || !str_contains($line, '=')) {
            continue;
        }
        [$name, $value] = array_map('trim', explode('=', $line, 2));
        $value = trim($value, "\"'");
        if ($name !== '' && getenv($name) === false) {
            putenv("{$name}={$value}");
        }
    }
}

loadProjectEnv(__DIR__ . '/.env');

$apiKey = getenv('OPENAI_API_KEY');
if ($apiKey === false || $apiKey === '') {
    fwrite(STDERR, "Set the OPENAI_API_KEY environment variable first.\n");
    exit(1);
}
$model = getenv('OPENAI_MODEL') ?: DEFAULT_MODEL;

/** @var string[] $memory Every request and response, each prefixed with "user:", "assistant:" or "result:". */
$memory = [];

function askLlm(array $memory, string $apiKey, string $model): string
{
    $messages = [['role' => 'system', 'content' => SYSTEM_PROMPT]];
    foreach ($memory as $entry) {
        $role = str_starts_with($entry, 'assistant:') ? 'assistant' : 'user';
        $messages[] = ['role' => $role, 'content' => $entry];
    }

    $curl = curl_init(API_URL);
    curl_setopt_array($curl, [
        CURLOPT_POST => true,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'Authorization: Bearer ' . $apiKey],
        CURLOPT_POSTFIELDS => json_encode([
            'model' => $model,
            'messages' => $messages,
            'response_format' => ['type' => 'json_object'],
        ]),
    ]);
    $body = curl_exec($curl);
    $error = curl_error($curl);
    curl_close($curl);

    if ($body === false) {
        throw new RuntimeException('Request failed: ' . $error);
    }
    $data = json_decode($body, true);
    if (!isset($data['choices'][0]['message']['content'])) {
        throw new RuntimeException('Unexpected API response: ' . ($data['error']['message'] ?? $body));
    }

    return $data['choices'][0]['message']['content'];
}

function promptUser(string $prompt): ?string
{
    echo $prompt;
    $line = fgets(STDIN);

    return $line === false ? null : trim($line);
}

echo "Disk agent. Type 'exit' or 'quit' to leave.\n\n";

while (true) {
    $input = promptUser('You: ');
    if ($input === null || in_array(strtolower($input), ['exit', 'quit'], true)) {
        echo "Goodbye!\n";
        break;
    }
    if ($input === '') {
        continue;
    }
    $memory[] = 'user: ' . $input;

    for ($step = 0; $step < MAX_STEPS_PER_REQUEST; $step++) {
        try {
            $reply = askLlm($memory, $apiKey, $model);
        } catch (RuntimeException $exception) {
            echo 'Error: ' . $exception->getMessage() . "\n\n";
            break;
        }
        $memory[] = 'assistant: ' . $reply;

        $action = json_decode($reply, true);
        if (!is_array($action)) {
            echo "Agent (not valid JSON): $reply\n\n";
            break;
        }
        $command = trim((string) ($action['command'] ?? ''));
        echo 'Agent: ' . ($action['message'] ?? '') . "\n";
        if ($command === '') {
            echo "\n";
            break;
        }

        echo "Command: $command\n";
        if (strtolower(promptUser('Run it? [y/N] ') ?? '') !== 'y') {
            $memory[] = 'result: the user declined to run this command.';
            echo "Skipped.\n\n";
            break;
        }

        $outputLines = [];
        exec($command . ' 2>&1', $outputLines, $exitCode);
        $output = substr(implode("\n", $outputLines), 0, MAX_RESULT_LENGTH) ?: '(no output)';
        echo "$output\n";
        $memory[] = "result: exit code $exitCode\n$output";
    }
}
