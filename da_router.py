# da_router.py
from aiogram import Router, types, F,Dispatcher
from aiogram.enums import ParseMode



dp = Dispatcher()


da_router = Router()

# ⚠️ замените на ваш реальный file_id или HTTPS-URL
PHOTO_DA = "AgACAgIAAxkBAAIDfWjAL_HSjOFmBGTqqszC8drp6MfMAALi9DEbHyMBSn2K4_NMgzGQAQADAgADeQADNgQ"

DA_CAPTION = (
    "<b>Data Analyst (DA)</b> — это специалист, который собирает, очищает и анализирует данные,\n"
    "чтобы помогать компаниям принимать решения. Он находит закономерности, строит отчёты и дашборды,\n"
    "помогает бизнесу понимать клиентов и процессы.\n\n"
    "🔸 <b>Что делает:</b> строит дашборды и отчёты, готовит выборки, считает метрики, "
    "ищет инсайты, помогает принимать решения, проектирует трекинг и проверяет корректность данных.\n"
    "Маркетинговая аналитика, Продуктовая аналитика, Финансовая аналитика\n"
    "💼 <b>Навыки:</b> Статистика, основы вероятности, SQL и базы данных, "
    "Python/R, визуализация данных, бизнес-метрики (финансы, продукт, маркетинг), A/B-тестирование.\n"
    "💰 <b>Зарплата (оценка):</b> Junior 5–7 млн сум, Middle  8–12 млн сум, Senior 14–25 млн сум и выше."
)

def da_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="name")],
        [types.InlineKeyboardButton(text="🚀Начать учиться", callback_data="da_edu")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])

@da_router.callback_query(F.data == "DA")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    media = types.InputMediaPhoto(media=PHOTO_DA, caption=DA_CAPTION, parse_mode=ParseMode.HTML)
    try:
        await callback.message.edit_media(media=media, reply_markup=da_back_kb())
    except Exception:
        await callback.message.answer_photo(
            photo=PHOTO_DA, caption=DA_CAPTION, parse_mode=ParseMode.HTML, reply_markup=da_back_kb()
        )
