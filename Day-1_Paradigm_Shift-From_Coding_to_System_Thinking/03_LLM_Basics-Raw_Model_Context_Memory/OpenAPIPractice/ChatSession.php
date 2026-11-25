<?php

declare(strict_types=1);

final class OpenAiException extends RuntimeException
{
}

/**
 * Keeps one conversation's history and sends each new prompt to OpenAI with it.
 */
final class ChatSession
{
    private const DEFAULT_MODEL = 'gpt-4o-mini';
    private const SYSTEM_PROMPT = 'You are a helpful assistant.';
    private const ALLOWED_ROLES = ['user', 'assistant'];
    private const API_URL = 'https://api.openai.com/v1/chat/completions';

    /** @var array<int, array{role: string, content: string}> */
    private array $history = [];
    private string $model;
    private string $apiKey;

    /**
     * @param array<int, mixed> $history Earlier messages sent by the browser or left empty.
     */
    public function __construct(?string $model = null, array $history = [], ?string $apiKey = null)
    {
        self::loadProjectEnv(__DIR__ . '/.env');
        $this->apiKey = $apiKey ?? (string) getenv('OPENAI_API_KEY');
        $this->model = $model ?? ((string) getenv('OPENAI_MODEL') ?: self::DEFAULT_MODEL);

        foreach ($history as $item) {
            if (!is_array($item)) {
                continue;
            }
            $role = $item['role'] ?? null;
            $content = trim((string) ($item['content'] ?? ''));
            if (in_array($role, self::ALLOWED_ROLES, true) && $content !== '') {
                $this->history[] = ['role' => $role, 'content' => $content];
            }
        }
    }

    /**
     * Read KEY=VALUE lines from the project-root .env into the environment.
     * Like python-dotenv, values already set in the real environment win.
     */
    private static function loadProjectEnv(string $path): void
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

    /**
     * Send a prompt, remember the exchange, and return the reply text.
     */
    public function ask(string $prompt): string
    {
        if ($this->apiKey === '') {
            throw new OpenAiException('OPENAI_API_KEY is not set.');
        }

        $messages = [
            ['role' => 'system', 'content' => self::SYSTEM_PROMPT],
            ...$this->history,
            ['role' => 'user', 'content' => $prompt],
        ];

        $reply = $this->requestCompletion($messages);

        $this->history[] = ['role' => 'user', 'content' => $prompt];
        $this->history[] = ['role' => 'assistant', 'content' => $reply];

        return $reply;
    }

    /**
     * @param array<int, array{role: string, content: string}> $messages
     */
    private function requestCompletion(array $messages): string
    {
        $payload = json_encode(
            ['model' => $this->model, 'messages' => $messages],
            JSON_THROW_ON_ERROR
        );

        $curl = curl_init(self::API_URL);
        curl_setopt_array($curl, [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload,
            CURLOPT_HTTPHEADER => [
                'Content-Type: application/json',
                'Authorization: Bearer ' . $this->apiKey,
            ],
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => 60,
        ]);

        $body = curl_exec($curl);
        if ($body === false) {
            $error = curl_error($curl);
            curl_close($curl);
            throw new OpenAiException($error);
        }

        $status = (int) curl_getinfo($curl, CURLINFO_RESPONSE_CODE);
        curl_close($curl);

        $data = json_decode((string) $body, true);

        if ($status !== 200) {
            $message = is_array($data) ? ($data['error']['message'] ?? null) : null;
            throw new OpenAiException($message ?? "HTTP {$status}");
        }

        return (string) ($data['choices'][0]['message']['content'] ?? '');
    }
}
