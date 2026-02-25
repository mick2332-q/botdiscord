import os
from dotenv import load_dotenv
import discord
from discord.ext import commands
from perplexity import Perplexity  # Librería oficial

load_dotenv()
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

client = Perplexity(api_key=os.getenv('PERPLEXITY_API_KEY'))

@bot.event
async def on_ready():
    print(f'{bot.user} online en {len(bot.guilds)} servers')

@bot.command()
async def ping(ctx):
    await ctx.send(f'Pong! {round(bot.latency*1000)}ms')

@bot.command()
async def ai(ctx, *, pregunta):
    try:
        await ctx.send("🔍 Buscando con Perplexity Pro...")
        response = client.chat.completions.create(
            model="sonar-pro",  # ⭐ Pro model con web search
            messages=[{"role": "user", "content": pregunta}]
        )
        await ctx.send(response.choices[0].message.content)
    except Exception as e:
        print(f"Error: {e}")
        await ctx.send(f"❌ Error: {str(e)[:100]}")

bot.run(os.getenv('token'))
