from google.adk.runners import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai.types import Content, Part
from pariadi.agent import root_agent

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = 'Pariadi Asistant'

session_service = InMemorySessionService()

def initialize_session(app_name, user_id, session_id):
    session = session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id,
    )
    return session

def remove_session(app_name, user_id, session_id):
    session_service.delete_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id,
    )
    return True

def reset_session(app_name, user_id, session_id):
    remove_session(app_name=app_name, user_id=user_id, session_id=session_id)
    initialize_session(app_name=app_name, user_id=user_id, session_id=session_id)
    return True

def is_session_exists(app_name, user_id, session_id):
    session = session_service.get_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id,
    )
    return session is not None

def run_chat(app_name, user_id, session_id, question):
    try:
        result = []

        if not is_session_exists(app_name=app_name, user_id=user_id, session_id=session_id):
            initialize_session(app_name=app_name, user_id=user_id, session_id=session_id)

        # Initialize the runner
        runner = Runner(
            app_name=app_name,
            agent=root_agent,
            session_service=session_service,
        )

        user_message = Content(
            role="user",
            parts=[Part(text=question)],
        )

        for event in runner.run(
            user_id=user_id,
            session_id=session_id,
            new_message=user_message,
        ):
            if event.content and event.is_final_response():
                if event.content.role == "model":
                    for part in event.content.parts:
                        result.append(part.text)

        return result

    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    llm_responses = run_chat(app_name=APP_NAME, user_id=str(update.effective_user.id), session_id=str(update.effective_user.id), question='hallo, jelasin tentang kamu dong.')
    for response in llm_responses:
        await update.message.reply_text(response)

async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    llm_responses = run_chat(app_name=APP_NAME, user_id=str(update.effective_user.id), session_id=str(update.effective_user.id), question='maaf ya, kamu aku reset data sessionnya dulu.')
    reset_session(app_name=APP_NAME, user_id=str(update.effective_user.id), session_id=str(update.effective_user.id))
    start(update, context)
    

async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = {
        'id': update.effective_user.id,
        'first_name': update.effective_user.first_name,
        'last_name': update.effective_user.last_name,
        'username': update.effective_user.username,
        'language_code': update.effective_user.language_code,
    }
    llm_responses = run_chat(app_name=APP_NAME, user_id=str(user['id']), session_id=str(user['id']), question=update.message.text)
    for response in llm_responses:
        await update.message.reply_text(response)

def main():
    app = ApplicationBuilder().token(os.getenv("TELEGRAM_BOT_TOKEN")).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, answer))

    print('bot started')
    app.run_polling()

if __name__ == '__main__':
    main()