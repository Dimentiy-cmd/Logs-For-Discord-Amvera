<?php
session_start();
if (!isset($_SESSION['username'])) {
    header('Location: login.php');
}
include 'includes/config.php';
$mysqli = new mysqli($database_host, $database_user, $database_password, $database_name);
$logs = $mysqli->query("SELECT user_id, username, message_original, message_edits, message_id, time FROM message_edit ORDER BY id DESC");
?>
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <link rel="stylesheet" href="style.css">
    <title>МАЙОРОВЫ МАНХАРТ | Логи редактированных сообщений</title>
</head>
<body>
<?php
include 'includes/links.php';
?>
<table>
    <thead>
        <tr>
            <th colspan="6" style="text-align: center;">Логи редактированных сообщений</th>
        </tr>
        <tr><th>ID автора</th><th>Имя автора</th><th>Оригинал сообщения</th><th>Сообщение</th><th>ID сообщения</th><th>Время</th>
        </tr>
    </thead>
    <tbody>
    <?php
    foreach ($logs as $row) {
        echo '<tr>
                <td>' . htmlspecialchars($row['user_id']) . '</td>
                <td>' . htmlspecialchars($row['username']) . '</td>
                <td>' . htmlspecialchars($row['message_original']) . '</td>
                <td>' . htmlspecialchars($row['message_edits']) . '</td>
                <td>' . htmlspecialchars($row['message_id']) . '</td>
                <td>' . htmlspecialchars($row['time']) . '</td>
            </tr>';
    }
    ?>
    </tbody>
</table>
</body>
</html>