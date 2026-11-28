<?php

header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

require_once __DIR__ . '/db.php';

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(200);
    exit();
}

/**
 * دالة لحساب متوسط التقييمات وإجمالي العدد وتوزيع النجوم ديناميكيًا من قاعدة البيانات
 */
function getCommentStats($pdo) {
    try {
        $stmt = $pdo->query("
            SELECT
                COUNT(*) as total_reviews,
                AVG(rating) as avg_rating,
                SUM(CASE WHEN rating = 5 THEN 1 ELSE 0 END) as star_5,
                SUM(CASE WHEN rating = 4 THEN 1 ELSE 0 END) as star_4,
                SUM(CASE WHEN rating = 3 THEN 1 ELSE 0 END) as star_3,
                SUM(CASE WHEN rating = 2 THEN 1 ELSE 0 END) as star_2,
                SUM(CASE WHEN rating = 1 THEN 1 ELSE 0 END) as star_1
            FROM comments
        ");
        $row = $stmt->fetch(PDO::FETCH_ASSOC);

        $totalReviews = (int)($row['total_reviews'] ?? 0);
        $avgRating = $totalReviews > 0 ? round((float)$row['avg_rating'], 1) : 5.0;

        return [
            'total_reviews'  => $totalReviews,
            'average_rating' => $avgRating,
            'best_rating'    => 5,
            'worst_rating'   => 1,
            'breakdown'      => [
                5 => (int)($row['star_5'] ?? 0),
                4 => (int)($row['star_4'] ?? 0),
                3 => (int)($row['star_3'] ?? 0),
                2 => (int)($row['star_2'] ?? 0),
                1 => (int)($row['star_1'] ?? 0),
            ]
        ];
    } catch (Exception $e) {
        return [
            'total_reviews'  => 0,
            'average_rating' => 5.0,
            'best_rating'    => 5,
            'worst_rating'   => 1,
            'breakdown'      => [5 => 0, 4 => 0, 3 => 0, 2 => 0, 1 => 0]
        ];
    }
}

// =====================
// جلب التعليقات والإحصائيات (GET)
// =====================
if ($_SERVER['REQUEST_METHOD'] === 'GET') {

    try {

        $stmt = $pdo->query("
            SELECT
                id,
                name,
                email,
                text,
                rating,
                service_type,
                district,
                created_at
            FROM comments
            ORDER BY created_at DESC
        ");

        $comments = [];

        while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {

            $comments[] = [
                'id'           => (int)$row['id'],
                'name'         => $row['name'],
                'email'        => $row['email'],
                'text'         => $row['text'],
                'rating'       => (int)$row['rating'],
                'service_type' => $row['service_type'],
                'district'     => $row['district'],
                'date'         => $row['created_at']
            ];
        }

        $stats = getCommentStats($pdo);

        echo json_encode([
            'comments' => $comments,
            'stats'    => $stats
        ], JSON_UNESCAPED_UNICODE);

    } catch (Exception $e) {

        http_response_code(500);

        echo json_encode([
            'error' => $e->getMessage()
        ]);
    }

    exit();
}

// =====================
// إضافة تعليق (POST)
// =====================
if ($_SERVER['REQUEST_METHOD'] === 'POST') {

    $input = json_decode(file_get_contents("php://input"), true);

    if (!$input) {

        http_response_code(400);

        echo json_encode([
            'error' => 'بيانات غير صحيحة'
        ]);

        exit();
    }

    // فحص Honeypot لحظر البوتات الآلية (إذا تم ملء الحقل المخفي)
    $honeypot = trim($input['website_hp'] ?? '');
    if ($honeypot !== '') {
        http_response_code(400);
        echo json_encode([
            'error' => 'تم رصد نشاط غير مصرح به.'
        ], JSON_UNESCAPED_UNICODE);
        exit();
    }

    $name        = trim($input['name'] ?? '');
    $email       = trim($input['email'] ?? '');
    $text        = trim($input['text'] ?? '');
    $rating      = (int)($input['rating'] ?? 5);
    $serviceType = trim($input['service_type'] ?? 'نقل عفش شامل');
    $district    = trim($input['district'] ?? 'مدينة الرياض');

    if ($name == '' || $email == '' || $text == '') {

        http_response_code(400);

        echo json_encode([
            'error' => 'جميع الحقول مطلوبة'
        ]);

        exit();
    }

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {

        http_response_code(400);

        echo json_encode([
            'error' => 'البريد الإلكتروني غير صحيح'
        ]);

        exit();
    }

    if (mb_strlen($text) < 10) {

        http_response_code(400);

        echo json_encode([
            'error' => 'التعليق قصير جداً (10 أحرف على الأقل)'
        ]);

        exit();
    }

    if (mb_strlen($text) > 1000) {

        http_response_code(400);

        echo json_encode([
            'error' => 'التعليق طويل جداً (الحد الأقصى 1000 حرف)'
        ]);

        exit();
    }

    $rating = max(1, min(5, $rating));

    try {

        // فحص منع التكرار خلال 3 دقائق من نفس البريد
        $checkStmt = $pdo->prepare("
            SELECT COUNT(*)
            FROM comments
            WHERE email = :email
              AND created_at > (NOW() - INTERVAL 3 MINUTE)
        ");
        $checkStmt->execute([':email' => $email]);
        if ($checkStmt->fetchColumn() > 0) {
            http_response_code(429);
            echo json_encode([
                'error' => 'لقد قمت بإرسال تقييم مؤخراً. يرجى الانتظار بضع دقائق قبل إرسال تقييم جديد.'
            ], JSON_UNESCAPED_UNICODE);
            exit();
        }

        $stmt = $pdo->prepare("
            INSERT INTO comments
            (
                name,
                email,
                text,
                rating,
                service_type,
                district
            )
            VALUES
            (
                :name,
                :email,
                :text,
                :rating,
                :service_type,
                :district
            )
        ");

        $stmt->execute([
            ':name'         => htmlspecialchars($name, ENT_QUOTES, 'UTF-8'),
            ':email'        => $email,
            ':text'         => htmlspecialchars($text, ENT_QUOTES, 'UTF-8'),
            ':rating'       => $rating,
            ':service_type' => htmlspecialchars($serviceType, ENT_QUOTES, 'UTF-8'),
            ':district'     => htmlspecialchars($district, ENT_QUOTES, 'UTF-8')
        ]);

        $id = $pdo->lastInsertId();

        $stmt = $pdo->prepare("
            SELECT *
            FROM comments
            WHERE id = ?
        ");

        $stmt->execute([$id]);

        $comment = $stmt->fetch(PDO::FETCH_ASSOC);

        $stats = getCommentStats($pdo);

        echo json_encode([
            'success' => true,
            'comment' => [
                'id'           => (int)$comment['id'],
                'name'         => $comment['name'],
                'email'        => $comment['email'],
                'text'         => $comment['text'],
                'rating'       => (int)$comment['rating'],
                'service_type' => $comment['service_type'],
                'district'     => $comment['district'],
                'date'         => $comment['created_at']
            ],
            'stats' => $stats
        ], JSON_UNESCAPED_UNICODE);

    } catch (Exception $e) {

        http_response_code(500);

        echo json_encode([
            'error' => $e->getMessage()
        ]);
    }

    exit();
}

http_response_code(405);

echo json_encode([
    'error' => 'Method Not Allowed'
]);