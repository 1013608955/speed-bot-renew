"""
调试：查看 send_message 实际发给了哪个实体
"""

import asyncio
import os
import sys
import socks
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ.get("API_ID", "0"))
API_HASH = os.environ.get("API_HASH", "")
SESSION_STRING = os.environ.get("SESSION_STRING", "")
PROXY = (socks.SOCKS5, "127.0.0.1", 7897)


async def main():
    client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH, proxy=PROXY)
    await client.connect()

    try:
        # 查找实体信息
        entity = await client.get_entity("@speed_bot")
        print(f"Entity type: {type(entity).__name__}")
        print(f"Entity ID: {entity.id}")
        print(f"Entity title/name: {getattr(entity, 'title', None) or getattr(entity, 'first_name', None)}")
        print(f"Entity username: {getattr(entity, 'username', None)}")
        print(f"Entity bot: {getattr(entity, 'bot', None)}")
        print()

        # 发送消息
        result = await client.send_message("@speed_bot", "/renew")
        print(f"Message sent to: {result.chat_id}")
        print(f"Message peer: {result.peer_id}")
        print(f"Message text: {result.message}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
