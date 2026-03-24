from aiogram import Router, types, F
from aiogram.enums import ParseMode

dmm_educati = Router()

DMM_educati_CAPTION = (
    "<b>Вот ссылки на курсы которые ты должен пройти для выхода на стажировку:</b>\n\n"
    "<a href='https://alison.com/tag/digital-marketing'>Alison — бесплатные курсы по Digital Marketing</a>\n\n"
    "<a href='https://www.simplilearn.com/master-in-digital-marketing'>Simplilearn — Free Digital Marketing Basics Course</a>\n\n"
    "<a href='https://www.coursera.org/career-academy/roles/digital-marketing-specialist'>Coursera</a>\n\n"
    "<a href='https://stepik.org/course/191904/promo?search=7999441817'>Stepik Мессенджер-маркетинг</a>\n\n"
    "<a href='https://stepik.org/course/183827/promo?search=7999441813'>Stepik Основы маркетинга для социальных предпринимателей</a>\n\n"
    "<a href='https://stepik.org/course/102002/promo?search=7999441810'>Stepik Интернет-маркетинг для начинающих</a>\n\n"
    "<a href='https://stepik.org/course/95702/promo?search=7899568865'>Stepik Art of soft skills: гибкие навыки для жизни и учебы</a>\n\n"
    "<a href='https://stepik.org/course/105225/promo?search=7899568863'>Stepik Soft skills: незаменимые жизненные навыки</a>\n\n"
    "Выбери понравившиеся курсы из списка, пройди их и возвращайся сюда. "
    "Тебя ждёт тест, который покажет, готов ли ты к стажировке."
)

def dmm_educati_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="dmm_educat")],
        [types.InlineKeyboardButton(text="🚀 Пройти тест", callback_data="dmm_edu_test")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])

@dmm_educati.callback_query(F.data == "dmm_educati")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(
            DMM_educati_CAPTION,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=False,
            reply_markup=dmm_educati_back_kb()
        )
    except Exception:
        await callback.message.answer(
            DMM_educati_CAPTION,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=False,
            reply_markup=dmm_educati_back_kb()
        )
