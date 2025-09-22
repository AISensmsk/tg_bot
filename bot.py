from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

TOKEN = "8481140753:AAFdEjEjjgX9YVTp0jH9qpEd-DwIdwUpkHA"
WELCOME_TEMPLATE = "Welcome, {name}! Glad to have you in {chat}!"

async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.new_chat_members:
        return

    chat_title = update.message.chat.title or "the chat"
    for new_member in update.message.new_chat_members:
        message = WELCOME_TEMPLATE.format(name=new_member.first_name, chat=chat_title)
        await context.bot.send_message(chat_id=update.effective_chat.id, text=message)

def main() -> None:
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_new_member))
    application.run_polling()

if __name__ == "__main__":
    main()