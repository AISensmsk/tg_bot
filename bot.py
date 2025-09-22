import logging
import os
from typing import Final

from telegram import Update
from telegram.constants import ChatMemberStatus
from telegram.ext import Application, ChatMemberHandler, ContextTypes

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

TOKEN_ENV_VAR: Final[str] = "BOT_TOKEN"
WELCOME_MESSAGE: Final[str] = "Привет, добро пожаловать в команду !"


def _did_member_join(previous_status: str, new_status: str) -> bool:
    previously_member = previous_status in {
        ChatMemberStatus.MEMBER,
        ChatMemberStatus.ADMINISTRATOR,
        ChatMemberStatus.OWNER,
    }
    is_member = new_status in {
        ChatMemberStatus.MEMBER,
        ChatMemberStatus.ADMINISTRATOR,
        ChatMemberStatus.OWNER,
    }
    return not previously_member and is_member


async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_member = update.chat_member
    if not chat_member:
        return

    old_status = chat_member.old_chat_member.status
    new_status = chat_member.new_chat_member.status

    if _did_member_join(old_status, new_status):
        new_user = chat_member.new_chat_member.user
        if new_user.is_bot:
            return
        await context.bot.send_message(chat_id=chat_member.chat.id, text=WELCOME_MESSAGE)


def main() -> None:
    token = os.getenv(TOKEN_ENV_VAR)
    if not token:
        raise RuntimeError(
            f"Bot token is not configured. Set the {TOKEN_ENV_VAR} environment variable."
        )

    application = Application.builder().token(token).build()
    application.add_handler(ChatMemberHandler(welcome_new_member, ChatMemberHandler.CHAT_MEMBER))

    logger.info("Bot started")
    application.run_polling()


if __name__ == "__main__":
    main()
