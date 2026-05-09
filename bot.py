import discord
import random

# Hak akses bot
intents = discord.Intents.default()
intents.message_content = True

# Membuat bot
client = discord.Client(intents=intents)

# Saat bot online
@client.event
async def on_ready():
    print(f'Bot login sebagai {client.user}')

# Saat menerima pesan
@client.event
async def on_message(message):

    # Agar bot tidak membalas dirinya sendiri
    if message.author == client.user:
        return

    # Command halo
    if message.content.startswith('$halo'):
        await message.channel.send("Halo juga!")

    # Command bye
    elif message.content.startswith('$bye'):
        await message.channel.send("👋 Sampai jumpa!")

    # Command ping
    elif message.content.startswith('$ping'):
        await message.channel.send("Pong!")

    # Command random angka
    elif message.content.startswith('$random'):
        angka = random.randint(1, 100)
        await message.channel.send(f'Angka random: {angka}')

    # Command help
    elif message.content.startswith('$help'):
        await message.channel.send(
            '''
Command bot:
$halo
$bye
$ping
$random
$help
            '''
        )

    # Balasan otomatis
    elif "$hai" in message.content.lower():
        await message.channel.send("Hai juga!")

    else:
        await message.channel.send("Aku tidak mengerti command itu.")

# Menjalankan bot
client.run("YOUR TOKEN")
