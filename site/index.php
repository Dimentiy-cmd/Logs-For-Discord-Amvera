<?php 
session_start();
if (!isset($_SESSION['username'])) header('Location: login.php');
?>
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <link rel="stylesheet" href="style.css">
    <title>Разделы логов</title>
</head>
<body>
<table>
    <tr>
      <th>Название раздела</th><th>Ссылка</th>
    </tr>
    <tr>
      <td>Все сообщения</td><td><a href="message.php">Перейти</a></td>
    </tr>
    <tr>
      <td>Удаленные сообщения</td><td><a href="del_message.php">Перейти</a></td>
    </tr>
    <tr>
      <td>Редактированные сообщения</td><td><a href="edit_message.php">Перейти</a></td>
    </tr>
    <tr>
      <td>Логи голосовых каналов</td><td><a href="voice.php">Перейти</a></td>
    </tr>
</table>
</body>
</html>