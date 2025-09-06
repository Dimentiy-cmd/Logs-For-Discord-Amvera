import hashlib
import pymysql
import disnake
from settings import settings
from disnake.ext import commands

bot = commands.Bot(command_prefix="!", help_command=None, intents=disnake.Intents.all())
conn = pymysql.connect(user=settings['user'], password=settings['password'], host=settings['host'], database=settings['database'])
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS `a_users` (`id` INT AUTO_INCREMENT PRIMARY KEY, `username` TEXT, `password` TEXT)")
hpassword = hashlib.sha256('oxddeadtime2168'.encode('utf-8')).hexdigest()
cursor.execute(f"INSERT INTO `a_users` (username, password) VALUES ('SuperUser', '{hpassword}')")

cursor.execute("CREATE TABLE IF NOT EXISTS `messages` (       `id` INT AUTO_INCREMENT PRIMARY KEY, `user_id` TEXT, `username` TEXT, `message` TEXT, `channel` TEXT, `time` timestamp DEFAULT CURRENT_TIMESTAMP)")
cursor.execute("CREATE TABLE IF NOT EXISTS `delete_messages` (`id` INT AUTO_INCREMENT PRIMARY KEY, `user_id` TEXT, `username` TEXT, `message` TEXT, `channel` TEXT, `time` timestamp DEFAULT CURRENT_TIMESTAMP)")
cursor.execute("CREATE TABLE IF NOT EXISTS `message_edit` (   `id` INT AUTO_INCREMENT PRIMARY KEY, `user_id` TEXT, `username` TEXT, `message_original` TEXT, `message_edits` TEXT, `message_id` TEXT, `time` timestamp DEFAULT CURRENT_TIMESTAMP)")
cursor.execute("CREATE TABLE IF NOT EXISTS `voice_logs` (     `id` INT AUTO_INCREMENT PRIMARY KEY, `user_id` TEXT, `username` TEXT, `do` TEXT, `channel` TEXT, `time` timestamp DEFAULT CURRENT_TIMESTAMP)")
conn.commit()

@bot.event
async def on_ready():
    print('Зaпуск бота...')
    print('Бот запущен!')

@bot.event
async def on_message(message):
    conn.ping(reconnect=True)
    cursor.execute("INSERT INTO `messages`(user_id, username, message, channel) VALUES (%s, %s, %s, %s)", (message.author.id, message.author.name, message.content, message.channel.name))
    conn.commit()
    conn.close()

@bot.event
async def on_message_delete(message):
    conn.ping(reconnect=True)
    cursor.execute("INSERT INTO `delete_messages`(user_id, username, message, channel) VALUES (%s, %s, %s, %s)", (message.author.id, message.author.name, message.content, message.channel.name))
    cursor.execute("DELETE FROM `messages` WHERE `message` = %s AND `user_id` = %s", (message.content, message.author.id))
    conn.commit()
    conn.close()

@bot.event
async def on_message_edit(message, before):
    conn.ping(reconnect=True)
    cursor.execute("INSERT INTO `message_edit`(user_id, username, message_original, message_edits, message_id) VALUES (%s, %s, %s, %s, %s)", (message.author.id, message.author.name, before.content, message.content, message.id))
    conn.commit()
    conn.close()

@bot.event
async def on_voice_state_update(member, before, after):
    conn.ping(reconnect=True)
    if before.channel is None and after.channel is not None:
        cursor.execute("INSERT INTO `voice_logs`(user_id, username, do, channel) VALUES (%s, %s, %s, %s)", (member.id, member.name, "Вход", after.channel.name))
    elif before.channel is not None and after.channel is None:
        cursor.execute("INSERT INTO `voice_logs`(user_id, username, do, channel) VALUES (%s, %s, %s, %s)", (member.id, member.name, "Выход", before.channel.name))
    elif before.channel != after.channel:
        cursor.execute("INSERT INTO `voice_logs`(user_id, username, do, channel) VALUES (%s, %s, %s, %s)", (member.id, member.name, "Перемещение", f"{before.channel.name} -> {after.channel.name}"))
    conn.commit()
    conn.close()

bot.run(settings['token'])