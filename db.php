<?php

$host = "localhost";
$dbname = "u871537722_comments";
$username = "u871537722_comments";
$password = "Comments-Fashne2030";

try {
    $pdo = new PDO(
        "mysql:host=$host;dbname=$dbname;charset=utf8mb4",
        $username,
        $password
    );

    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

} catch (PDOException $e) {
    http_response_code(500);
    die(json_encode(['error' => 'Service unavailable']));
}