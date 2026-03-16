import discord 
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv("token.env")

def load_discord_token(env_path: str = "token.env") -> str | None:
    if not os.path.exists(env_path):
        return None

    with open(env_path, "r", encoding="utf-8") as env_file:
        for raw_line in env_file:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("DISCORD_TOKEN="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None

intents = discord.Intents.all()


class MyBot(commands.Bot):
    async def setup_hook(self):
        await self.load_extension("commands.moderation_commands")
        await self.load_extension("commands.info_commands")
        await self.tree.sync()


bot = MyBot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

token = os.getenv("DISCORD_TOKEN") or load_discord_token("token.env")
if not token:
    raise ValueError("Переменная DISCORD_TOKEN не найдена в token.env")

bot.run(token)