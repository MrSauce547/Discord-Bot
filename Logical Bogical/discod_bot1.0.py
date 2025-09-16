import discord
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")


class Client(discord.Client):
    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")

        self.loop.create_task(self.send_messages_loop())

    async def send_messages_loop(self):
        channel_id = 1399004688086470754
        channel = self.get_channel(channel_id)

        while True:
            await channel.send("Asad Is Cool")
            await asyncio.sleep(60)

    async def on_message(self, message):
        print(f"Message from {message.author}: {message.content}")


intents = discord.Intents.default()
intents.message_content = True

client = Client(intents=intents)

client.run(TOKEN)
