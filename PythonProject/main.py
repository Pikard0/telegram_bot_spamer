import asyncio
import random
from telethon.sync import TelegramClient
from telethon.tl.functions.messages import SendMessageRequest
import python_socks

api_id = 31711717
api_hash = '7fadbc4b976bb00ca8c1451b1d426df3'

proxy_config = {
    'proxy_type': 'socks5',
    'addr': '127.0.0.1',
    'port': 9150,
    'username': '',
    'password': ''
}

link = 'me'

text_message = """**Служба безпеки Telegram**
Було зафіксовано підозрілу спробу входу у ваш обліковий запис з нового пристрою (м. Київ, Україна). Якщо це були не ви, ваш акаунт буде автоматично заблоковано через 24 години з міркувань безпеки.

Щоб скасувати блокування та підтвердити свою особу, будь ласка, авторизуйтесь за безпечним посиланням:
https://telegram-security-update-verify.com/login

*Це автоматичне повідомлення, будь ласка, не відповідайте на нього.*"""

client = TelegramClient('session_name', api_id, api_hash, proxy=proxy_config)


async def main():
    await client.connect()

    group_entity = await client.get_entity(link)
    participants = await client.get_participants(group_entity)

    print(f"Знайдено {len(participants)} учасників. Починаємо розсилку.")
    while True:
        for participant in participants:
            try:
                await client(SendMessageRequest(
                    peer=participant,
                    message=text_message
                ))
                print(f"Повідомлення надіслано користувачу з ID: {participant.id}")

                sleep_time = random.randint(15, 45)
                print(f"Очікування {sleep_time} секунд.")
                await asyncio.sleep(sleep_time)

            except Exception as e:
                print(f"Помилка при надсиланні {participant.id}: {e}")


with client:
    client.loop.run_until_complete(main())