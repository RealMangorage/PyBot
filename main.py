import discord
from discord.ext import commands
import os
import webserver

DISCORD_TOKEN = os.environ['DISCORD_TOKEN']
MENTIONED_USER_ID = '194596094200643584'

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_message(message):
    if MENTIONED_USER_ID in [str(user.id) for user in message.mentions]:
        try:
            await message.author.send('Howdy!')
        except:
            await message.channel.send('Sorry, I tried to DM you!.')
    await bot.process_commands(message)

webserver.keep_alive()
bot.run(DISCORD_TOKEN)
