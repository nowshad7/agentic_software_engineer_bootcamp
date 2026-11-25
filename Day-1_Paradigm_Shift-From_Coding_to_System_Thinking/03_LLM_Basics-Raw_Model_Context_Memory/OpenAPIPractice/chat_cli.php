<?php

declare(strict_types=1);

require __DIR__ . '/ChatSession.php';

const EXIT_COMMANDS = ['exit', 'quit'];

$session = new ChatSession();
echo "OpenAI chat. Type 'exit' or 'quit' to leave.\n\n";

while (true) {
    echo 'You: ';
    $line = fgets(STDIN);
    if ($line === false) {
        echo "\nGoodbye!\n";
        break;
    }

    $prompt = trim($line);
    if ($prompt === '') {
        continue;
    }
    if (in_array(strtolower($prompt), EXIT_COMMANDS, true)) {
        echo "Goodbye!\n";
        break;
    }

    try {
        $reply = $session->ask($prompt);
    } catch (OpenAiException $error) {
        echo "Error: OpenAI request failed: {$error->getMessage()}\n\n";
        continue;
    }

    echo "AI: {$reply}\n\n";
}
