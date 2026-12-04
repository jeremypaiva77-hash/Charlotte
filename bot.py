import discord
from discord.ext import commands
import os

# Charlotte's configuration
intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Charlotte is online as {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.send("Hello! I'm Charlotte, your personal AI assistant.")

@bot.command()
async def join(ctx):
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        await channel.connect()
        await ctx.send("I'm here! Charlotte has joined the voice channel.")
    else:
        await ctx.send("You need to join a voice channel first.")

@bot.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("Goodbye! I'll be here when you need me.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if bot.user in message.mentions:
        await message.channel.send(
            f"Hello {message.author.display_name}! I'm Charlotte. How can I help?"
        )

    await bot.process_commands(message)

bot.run(os.environ["DISCORD_TOKEN"])
