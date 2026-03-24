# pm_router.py
from aiogram import Router, types, F
from aiogram.enums import ParseMode

pm_router = Router()

# ⚠️ замените на ваш реальный file_id или HTTPS-URL
PHOTO_PM = "AgACAgIAAxkBAAIDf2jAMFPofldljS_pXpgEJMR8S4vbAALk9DEbHyMBSnh58wnavEnFAQADAgADeQADNgQ"

PM_CAPTION = (
    "<b>Product Manager (PM)</b> — отвечает за продуктовую стратегию и результат.\n\n"
    "🔸 <b>Что делает:</b> исследует рынок и пользователей, формирует видение продукта, "
    "ставит цели и метрики, приоритизирует задачи, управляет бэклогом, согласует со стейкхолдерами, "
    "запускает и измеряет влияние фич.\n"
    "💼 <b>Навыки:</b> аналитическое мышление, коммуникация, приоритизация, JTBD/UX-исследования, "
    "SQL/аналитика на базовом уровне, работа с метриками (AARRR, North Star).\n"
    "💰 <b>Зарплата (оценка):</b> Junior 800–1500$, Middle 1500–3000$, Senior 3000–6000+ (сильно зависит от рынка)."
)

def pm_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="name")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])

@pm_router.callback_query(F.data == "PM")
async def show_pm(callback: types.CallbackQuery) -> None:
    await callback.answer()
    media = types.InputMediaPhoto(media=PHOTO_PM, caption=PM_CAPTION, parse_mode=ParseMode.HTML)
    try:
        await callback.message.edit_media(media=media, reply_markup=pm_back_kb())
    except Exception:
        await callback.message.answer_photo(
            photo=PHOTO_PM, caption=PM_CAPTION, parse_mode=ParseMode.HTML, reply_markup=pm_back_kb()
        )
