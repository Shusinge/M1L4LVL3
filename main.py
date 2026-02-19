import discord
from discord.ext import commands
from config import token
from logic import Pokemon
import random

# Setting up intents for the bot
intents = discord.Intents.default()  # Getting the default settings
intents.messages = True              # Allowing the bot to process messages
intents.message_content = True       # Allowing the bot to read message content
intents.guilds = True                # Allowing the bot to work with servers (guilds)

# Creating a bot with a defined command prefix and activated intents
bot = commands.Bot(command_prefix='!', intents=intents)

# An event that is triggered when the bot is ready to run
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')  # Outputs the bot's name to the console


@bot.command()
async def go(ctx):
    author = ctx.author.name
    if author not in Pokemon.pokemons.keys():
        pokemon = Pokemon(author)

        # Random chance untuk rare Pokémon
        if random.randint(1, 100) <= 5:  # 5% chance
            pokemon.is_rare = True
            await ctx.send(f"🎉 {author} menemukan Pokémon langka! Bonus super aktif!")
        else:
            pokemon.is_rare = False

        # Kirim info Pokémon
        await ctx.send(await pokemon.info())

        # Kirim gambar Pokémon
        image_url = await pokemon.show_img()
        if image_url:
            embed = discord.Embed()
            embed.set_image(url=image_url)
            await ctx.send(embed=embed)
        else:
            await ctx.send("Failed to upload an image of the Pokémon.")
    else:
        await ctx.send("You've already created your own Pokémon.")

@bot.command()
async def del_poke(ctx):
    author = ctx.author.name
    if author not in Pokemon.pokemons.keys():
        await ctx.send('kamu belum bikin pokemon')
    else:
        del Pokemon.pokemons[author]
        await ctx.send('berhasil menghapus pokemon')

@bot.command()
async def feed(ctx):
    author = ctx.author.name
    if author not in Pokemon.pokemons.keys():
        await ctx.send("Kamu belum punya Pokémon. Gunakan `!go` dulu!")
    else:
        pokemon = Pokemon.pokemons[author]
        pokemon.level += 1  # Naik level setiap kali diberi makan
        await ctx.send(f"{author} memberi makan {pokemon.name}! Level sekarang: {pokemon.level}")

@bot.command()
async def start(ctx):
    await ctx.send("Welcome to the Pokémon game!")

# Running the bot
bot.run(token)
