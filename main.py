from keep_alive import keep_alive
import discord
from discord.ext import commands
from discord import app_commands
import random
import os

# ========== СПИСОК ГЕРОЕВ MLBB (103 героя) ==========
HEROES = {
    "Tank": [
        "Tigreal", "Akai", "Franco", "Minotaur", "Lolita",
        "Johnson", "Gatot Kaca", "Uranus", "Belerick", "Khufra",
        "Esmeralda", "Atlas", "Baxia", "Gloo", "Edith",
        "Fredrinn", "Chip"
    ],
    "Fighter": [
        "Balmond", "Alpha", "Freya", "Chou", "Bane",
        "Zilong", "Ruby", "Sun", "Roger", "Jawhead",
        "Martis", "Aldous", "Leomord", "Terizla", "X.Borg",
        "Dyrroth", "Masha", "Silvanna", "Yu Zhong", "Khaleed",
        "Paquito", "Phoveus", "Aulus", "Fredrinn", "Yin",
        "Lapu-Lapu", "Thamuz", "Badang", "Guinevere"
    ],
    "Assassin": [
        "Saber", "Alucard", "Karina", "Fanny", "Natalia",
        "Yi Sun-shin", "Lancelot", "Helcurt", "Lesley",
        "Selena", "Hanzo", "Benedetta", "Ling", "Hayabusa",
        "Gusion", "Wanwan", "Natan", "Arlott", "Joy",
        "Suyou"
    ],
    "Mage": [
        "Alice", "Nana", "Eudora", "Gord", "Cyclops",
        "Kagura", "Valir", "Aurora", "Odette", "Zhask",
        "Harley", "Lunox", "Vale", "Lylia", "Pharsa",
        "Cecilion", "Yve", "Mathilda", "Valentina", "Xavier",
        "Julian", "Novaria", "Zhuxin", "Chang'e"
    ],
    "Marksman": [
        "Layla", "Miya", "Bruno", "Clint", "Moskov",
        "Irithel", "Karrie", "Granger", "Claude", "Kimmy",
        "Beatrix", "Melissa", "Ixia", "Brody", "Popol and Kupa",
        "Hanabi"
    ],
    "Support": [
        "Estes", "Angela", "Faramis", "Rafaela", "Diggie",
        "Floryn", "Mathilda", "Kaja", "Carmilla", "Luo Yi"
    ]
}

ALL_HEROES = []
seen = set()
for role, heroes in HEROES.items():
    for hero in heroes:
        if hero not in seen:
            ALL_HEROES.append({"name": hero, "role": role})
            seen.add(hero)

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

ROLE_COLORS = {
    "Tank": 0x3498db, "Fighter": 0xe74c3c, "Assassin": 0x9b59b6,
    "Mage": 0x1abc9c, "Marksman": 0xf39c12, "Support": 0x2ecc71
}
ROLE_EMOJIS = {
    "Tank": "🛡️", "Fighter": "⚔️", "Assassin": "🗡️",
    "Mage": "🔮", "Marksman": "🏹", "Support": "💚"
}

@bot.event
async def on_ready():
    print(f"✅ Бот {bot.user} онлайн! Героев: {len(ALL_HEROES)}")
    await bot.change_presence(activity=discord.Game(name="MLBB | !random | !team"))
    try:
        synced = await bot.tree.sync()
        print(f"🔄 Slash команд: {len(synced)}")
    except Exception as e:
        print(f"❌ {e}")

@bot.command(name="random", aliases=["r", "рандом"])
async def random_hero(ctx, role: str = None):
    if role:
        role_cap = role.capitalize()
        if role_cap not in HEROES:
            await ctx.send(f"❌ Роль не найдена. Доступные: {', '.join(HEROES.keys())}")
            return
        hero_name = random.choice(HEROES[role_cap])
        hero_role = role_cap
    else:
        hero = random.choice(ALL_HEROES)
        hero_name, hero_role = hero["name"], hero["role"]

    emoji = ROLE_EMOJIS.get(hero_role, "🎮")
    embed = discord.Embed(title="🎲 Случайный герой MLBB",
                          description=f"## {emoji} **{hero_name}**",
                          color=ROLE_COLORS.get(hero_role, 0xffffff))
    embed.add_field(name="Роль", value=f"{emoji} {hero_role}", inline=True)
    embed.set_footer(text=f"Запросил: {ctx.author.display_name} • !random [роль]")
    await ctx.send(embed=embed)

@bot.command(name="team", aliases=["тим"])
async def random_team(ctx, size: int = 5):
    if size < 1 or size > 10:
        await ctx.send("❌ Размер команды от 1 до 10.")
        return
    team = random.sample(ALL_HEROES, min(size, len(ALL_HEROES)))
    embed = discord.Embed(title=f"👥 Случайная команда ({size} героев)", color=0xf1c40f)
    text = ""
    for i, h in enumerate(team, 1):
        text += f"`{i}.` {ROLE_EMOJIS.get(h['role'],'🎮')} **{h['name']}** — {h['role']}\n"
    embed.description = text
    embed.set_footer(text=f"Запросил: {ctx.author.display_name}")
    await ctx.send(embed=embed)

@bot.command(name="vs", aliases=["дуэль"])
async def random_vs(ctx):
    h1, h2 = random.sample(ALL_HEROES, 2)
    embed = discord.Embed(title="⚔️ Случайная дуэль MLBB", color=0xe74c3c)
    embed.add_field(name=f"{ROLE_EMOJIS.get(h1['role'],'🎮')} {h1['name']}", value=h1['role'], inline=True)
    embed.add_field(name="VS", value="⚡", inline=True)
    embed.add_field(name=f"{ROLE_EMOJIS.get(h2['role'],'🎮')} {h2['name']}", value=h2['role'], inline=True)
    await ctx.send(embed=embed)

@bot.command(name="roles", aliases=["роли"])
async def list_roles(ctx):
    embed = discord.Embed(title="📋 Роли в MLBB", color=0x3498db)
    for role, heroes in HEROES.items():
        embed.add_field(name=f"{ROLE_EMOJIS.get(role,'🎮')} {role}", value=f"{len(heroes)} героев", inline=True)
    embed.set_footer(text=f"Всего уникальных: {len(ALL_HEROES)}")
    await ctx.send(embed=embed)

@bot.command(name="heroes", aliases=["герои"])
async def list_heroes(ctx, role: str = None):
    if not role:
        await ctx.send("Укажи роль. Пример: `!heroes mage`")
        return
    role_cap = role.capitalize()
    if role_cap not in HEROES:
        await ctx.send(f"❌ Роль не найдена. Доступные: {', '.join(HEROES.keys())}")
        return
    embed = discord.Embed(title=f"{ROLE_EMOJIS.get(role_cap,'🎮')} Герои — {role_cap}",
                          description="\n".join([f"• {h}" for h in HEROES[role_cap]]),
                          color=ROLE_COLORS.get(role_cap, 0xffffff))
    embed.set_footer(text=f"Всего: {len(HEROES[role_cap])}")
    await ctx.send(embed=embed)

@bot.command(name="mlhelp", aliases=["команды"])
async def show_help(ctx):
    embed = discord.Embed(title="🎮 MLBB Randomizer — Команды", color=0x3498db)
    cmds = [
        ("!random [роль]", "Случайный герой"),
        ("!team [N]", "Команда из N героев (по умолч. 5)"),
        ("!vs", "Дуэль — 2 случайных героя"),
        ("!roles", "Список ролей"),
        ("!heroes [роль]", "Герои по роли"),
        ("!mlhelp", "Это сообщение"),
    ]
    for cmd, desc in cmds:
        embed.add_field(name=f"`{cmd}`", value=desc, inline=False)
    await ctx.send(embed=embed)

# Slash команды
@bot.tree.command(name="random", description="Случайный герой MLBB")
@app_commands.describe(role="Роль героя (необязательно)")
@app_commands.choices(role=[app_commands.Choice(name=r, value=r) for r in HEROES])
async def slash_random(interaction: discord.Interaction, role: str = None):
    if role:
        hero_name, hero_role = random.choice(HEROES[role]), role
    else:
        h = random.choice(ALL_HEROES)
        hero_name, hero_role = h["name"], h["role"]
    emoji = ROLE_EMOJIS.get(hero_role, "🎮")
    embed = discord.Embed(title="🎲 Случайный герой MLBB",
                          description=f"## {emoji} **{hero_name}**",
                          color=ROLE_COLORS.get(hero_role, 0xffffff))
    embed.add_field(name="Роль", value=f"{emoji} {hero_role}", inline=True)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="team", description="Случайная команда MLBB")
@app_commands.describe(size="Количество героев (1-10)")
async def slash_team(interaction: discord.Interaction, size: int = 5):
    if size < 1 or size > 10:
        await interaction.response.send_message("❌ Размер от 1 до 10.", ephemeral=True)
        return
    team = random.sample(ALL_HEROES, min(size, len(ALL_HEROES)))
    embed = discord.Embed(title=f"👥 Случайная команда ({size} героев)", color=0xf1c40f)
    embed.description = "\n".join(
        [f"`{i}.` {ROLE_EMOJIS.get(h['role'],'🎮')} **{h['name']}** — {h['role']}" for i, h in enumerate(team, 1)]
    )
    await interaction.response.send_message(embed=embed)

# Запуск
keep_alive()
TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    print("❌ Установи DISCORD_TOKEN!")
else:
    bot.run(TOKEN)
