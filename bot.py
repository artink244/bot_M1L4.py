import discord
from discord.ext import commands
import random 

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='', intents=intents)

@bot.event
async def on_ready():
    print("Bot online")
    print("Comandos carregados:", [c.name for c in bot.commands])


@bot.command("oi")
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command("JOJO REFERENCE" or "jojo reference" or "Jojo reference")
async def jojoreference(ctx):
        await ctx.send("https://tenor.com/view/jojo-jojo-reference-oh-shit-boi-is-this-a-motherfucking-jojos-reference-gif-17147476")

@bot.command("tuffo")
async def tuffos(ctx):
    await ctx.send(f'tuffos tuffos')

@bot.command()
async def musica(ctx):
    await ctx.send(f'esta função está em desenvolvimento... 🥶')

@bot.group("ele é legal?")
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')  

@bot.command("ZAHANDO" or "za hando" or "ZA HANDO" or "the hand" or "The hand")
@commands.has_permissions(manage_messages=True)
async def ZAHANDO(ctx, quantidade: int = 10):
    await ctx.channel.purge(limit=quantidade + 1)
    msg = await ctx.send(f'ZA HANDO! za hando apagou {quantidade} mensagens.')
    await msg.delete(delay=3)

@bot.command("cara ou coroa")
async def caraoucoroa(ctx):
    resultado = random.choice(["Cara", "Coroa"])
    
    if resultado == "Cara":
        emoji = "🪙 (Cara)"
    else:
        emoji = "👑 (Coroa)"
        
    await ctx.send(f'O resultado foi: **{emoji}**')




bot.run("")
