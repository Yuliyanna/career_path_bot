# qa_router.py
from aiogram import Router, types, F
from aiogram.enums import ParseMode

qa_router = Router()

# ⚠️ Замените на ваш реальный file_id или HTTPS-URL
PHOTO_QA = "AgACAgIAAxkBAAOXaLGKgky8i92ACaDEFp1zDnnNxS8AAoX-MRvAMpFJvYrv_JdsvWYBAAMCAAN5AAM2BA"

QA_CAPTION = (
    "<b>QA Engineer</b> — специалист по качеству ПО.\n\n"
    "🔸 <b>Что делает:</b> писать документацию для тестирования, поиск багов, отчёты; \n"
    "Automation QA — автотесты.\n"
    "💼 <b>Навыки:</b> основы тестирования, знание базы данных; \n"
    "инструмент управления рабочим процессом (Jira/YouTrack) \n"
    "для автоматизации тестирования нужна знать  языки программирования (Python,Java).\n"
    "💰 <b>Зарплата (оценка):</b> Junior от 4 млн сум, Middle от 8 млн сум, Senior от 10 млн сум."
)

def qa_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="name")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])

@qa_router.callback_query(F.data == "QA")
async def show_qa(callback: types.CallbackQuery) -> None:
    """Экран краткой информации о QA с картинкой."""
    await callback.answer()
    media = types.InputMediaPhoto(media=PHOTO_QA, caption=QA_CAPTION, parse_mode=ParseMode.HTML)
    try:
        await callback.message.edit_media(
            media=media,
            reply_markup=qa_back_kb()
        )
    except Exception:
        # если текущее сообщение нельзя редактировать как медиа — шлём новое фото
        await callback.message.answer_photo(
            photo=PHOTO_QA,
            caption=QA_CAPTION,
            parse_mode=ParseMode.HTML,
            reply_markup=qa_back_kb()
        )
