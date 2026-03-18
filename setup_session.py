"""
Telegram Session String 生成器
直接在终端运行：python setup_session.py
国内用户需要配置代理（修改下方 PROXY）
"""

import asyncio
import socks
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = 0           # 替换为你的 api_id
API_HASH = ""        # 替换为你的 api_hash
PROXY = (socks.SOCKS5, "127.0.0.1", 7897)  # 国内需要代理，海外可设为 None


async def main():
    client = TelegramClient(StringSession(), API_ID, API_HASH, proxy=PROXY, timeout=60)
    print("Connecting to Telegram...")
    await client.connect()
    print("Connected!")

    phone = input("Phone number (+86...): ").strip()
    print("Sending code...")
    await client.send_code_request(phone)
    print("Code sent to Telegram!")

    code = input("Enter code: ").strip()
    try:
        await client.sign_in(phone=phone, code=code)
    except Exception as e:
        if "password" in str(e).lower():
            pw = input("2FA password: ").strip()
            await client.sign_in(password=pw)
        else:
            print(f"Login failed: {e}")
            return

    session_string = client.session.save()
    print("\n" + "=" * 60)
    print("SESSION_STRING (copy to GitHub Secrets):")
    print("=" * 60)
    print(session_string)
    print("=" * 60)
    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
