from aiogram import Bot, Dispatcher

from services.commands_handler.commands.dev_and_fun import init_dev
from services.commands_handler.commands.callbacks import init_callbacks
from services.commands_handler.commands.ansible import init_ansible
from services.commands_handler.commands.scripts import init_scripts

from common.utils.config import config
from common.monitoring.metrics import start_metrics_server
from common.monitoring.middleware import MetricsMiddleware, CallbacksMiddleware

import asyncio

TOKEN = config['telegram_token']

BOT = Bot(token=TOKEN)

dp = Dispatcher()

dp.message.middleware(MetricsMiddleware())
dp.callback_query.middleware(CallbacksMiddleware())

#Инициализацию команд вписывать сюда
init_dev(dp)
init_callbacks(dp)
init_ansible(dp)
init_scripts(dp)

async def main() -> None:
    await dp.start_polling(BOT)


if __name__ == "__main__":
    start_metrics_server()
    asyncio.run(main())
