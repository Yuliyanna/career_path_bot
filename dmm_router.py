# dmm_router.py
from aiogram import Router, types, F
from aiogram.enums import ParseMode

dmm_router = Router()

# ⚠️ замените на ваш реальный file_id или HTTPS-URL
PHOTO_DMM = "AgACAgIAAxkBAAIDfmjAMCZYPSXM8ooo9etSbb942kRFAALj9DEbHyMBSm4sjJuPzUowAQADAgADeQADNgQ"

DMM_CAPTION = (
    "<b>Digital Marketing Manager (DMM)</b> — специалист, который помогает бизнесу привлекать клиентов "
    "в интернете через рекламу, аналитику и контент. Профессия объединяет творчество и аналитику; цель — "
    "рост продаж и узнаваемости бренда.\n\n"
    "🔸 <b>Что делает:</b> планирует и запускает рекламные кампании, управляет бюджетом, таргетом и креативами, "
    "работает с SEO/SEM, SMM, email, партнёрами и контентом; анализирует воронку и LTV/CAC/ROMI.\n"
    "💼 <b>Навыки:</b> SEO; контекстная реклама (Google Ads, Яндекс.Директ); таргет (Facebook, Instagram, VK); "
    "SMM; e-mail-маркетинг; контент-маркетинг; аналитика (GA4, Яндекс.Метрика); CRM.\n"
    "💰 <b>Зарплата (оценка):</b> Junior от 4 млн сум, Middle 6–10 млн сум, Senior 12–18+ млн сум."
)

def dmm_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="name")],
        [types.InlineKeyboardButton(text="🚀Начать учиться", callback_data="dmm_edu")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")]
    ])

@dmm_router.callback_query(F.data == "DMM")
async def show_dmm(callback: types.CallbackQuery) -> None:
    await callback.answer()
    media = types.InputMediaPhoto(media=PHOTO_DMM, caption=DMM_CAPTION, parse_mode=ParseMode.HTML)
    try:
        await callback.message.edit_media(media=media, reply_markup=dmm_back_kb())
    except Exception:
        await callback.message.answer_photo(
            photo=PHOTO_DMM, caption=DMM_CAPTION, parse_mode=ParseMode.HTML, reply_markup=dmm_back_kb()
        )
