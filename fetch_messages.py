import os
import json
import urllib.request

TOKEN = os.environ["DISCORD_BOT_TOKEN"]
CHANNEL_ID = "YOUR_CHANNEL_ID_HERE" # Replace with your actual Channel ID

url = f"https://discord.com{CHANNEL_ID}/messages?limit=20"
req = urllib.request.Request(url, headers={
    "Authorization": f"Bot {TOKEN}",
    "User-Agent": "DiscordBot (https://github.com, 1.0)"
})

with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())

# Save simplified message data
messages = [
    {
        "author": msg["author"]["username"],
        "content": msg["content"],
        "timestamp": msg["timestamp"]
    }
    for msg in reversed(data) # Reversed so oldest is first
]

with open("messages.json", "w", encoding="utf-8") as f:
    json.dump(messages, f, indent=2)
