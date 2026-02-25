"""import os
from dotenv import load_dotenv
import discord
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("token")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

@bot.command()
async def hola(ctx):
    await ctx.send("¡Hola!")

@bot.command()
async def comoestas(ctx):
    await ctx.send("¡Bien, gracias por preguntar!")


bot.run(TOKEN)"""
import os
from dotenv import load_dotenv
import discord
from discord.ext import commands
from groq import Groq

load_dotenv()
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

client = Groq(api_key=os.getenv('groq'))

@bot.event
async def on_ready():
    print(f'{bot.user} online en {len(bot.guilds)} servers')

@bot.command()
async def ping(ctx):
    await ctx.send(f'Pong! {round(bot.latency*1000)}ms')

@bot.command()
async def ai(ctx, *, pregunta):
    await ctx.send("🤖 Pensando...")
    chat = client.chat.completions.create(
        messages=[{"role": "user", "content": pregunta}],
        model="llama-3.1-8b-instant"  # GRATIS y rápido
    )
    respuesta = chat.choices[0].message.content
    await ctx.send(respuesta[:2000])  # Límite Discord

bot.run(os.getenv('token'))
