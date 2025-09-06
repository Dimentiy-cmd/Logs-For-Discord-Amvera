<?php 
session_start();
session_set_cookie_params(7200);
?>
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Авторизация в логах</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <form method="POST">
        <h1 style="color: white">Авторизация в системе логов</h1>
        <label>Логин</label>
        <input type="text" name="username" required>
        <label>Пароль</label>
        <input type="password" name="password" required>
        <input type="submit" value="Вход">
    </form>
    <?php
    $username = trim($_POST['username']);
    $password = hash('sha256', trim($_POST['password']));

    include 'includes/config.php';
    $mysqli = new mysqli($database_host, $database_user, $database_password, $database_name);
    $result = $mysqli->query("SELECT password FROM a_users WHERE username = '$username'");
    $row = $result->fetch_assoc();
    if ($password == $row['password']) {
        $_SESSION['username'] = $username;
        header("Location: index.php");
        exit();
    } else {
        echo "<p style='color: red;'>Неправильный пароль</p>";
    }
    ?>
</body>
</html>