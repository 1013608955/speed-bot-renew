"""
自动发送 /renew 给 @speed_bot
日常运行：python renew.py → 自动发送 /renew
"""

import asyncio
import os
import sys
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ.get("API_ID", "0"))
API_HASH = os.environ.get("API_HASH", "")
SESSION_STRING = os.environ.get("SESSION_STRING", "")
TARGET_BOT = "@Speed01_Bot"
MESSAGE = "/renew"


async def main():
    if not all([API_ID, API_HASH, SESSION_STRING]):
        print("❌ 缺少环境变量: API_ID, API_HASH, SESSION_STRING")
        sys.exit(1)

    client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)
    await client.connect()

    try:
        await client.send_message(TARGET_BOT, MESSAGE)
        print(f"✅ 已发送 '{MESSAGE}' 给 {TARGET_BOT}")
    except Exception as e:
        print(f"❌ 发送失败: {e}")
        sys.exit(1)
    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
