from aiogram import Router, types, F
from aiogram.enums import ParseMode

da_education1 = Router()

DA_education1_CAPTION = (
    "<b>Вот ссылки на курсы которые ты должен пройти для выхода на стажировку:</b>\n\n"
    "<a href='https://practicum.yandex.ru/trainer/data-analysis-basic/lesson/332b3d98-f351-451a-99a5-bed760a113ab/'>Yandex Практикум</a>\n\n"
    "<a href='https://ru.hexlet.io/programs/data-analytics-basics-free'>Hexlet</a>\n\n"
    "<a href='https://www.coursera.org/projects/google-analytics-for-beginners-marketing-essentials'>Coursera</a>\n\n"
    "<a href='https://stepik.org/course/250190/promo?search=7846779339'>Stepik Основы визуализации данных в Excel</a>\n\n"
    "<a href='https://stepik.org/course/170896/promo?search=7898880734'>Stepik Базовая аналитика</a>\n\n"
    "<a href='https://stepik.org/course/209607/promo?search=7898880741'>Stepik Аналитик данных: подготовка к собеседованию</a>\n\n"
    "<a href='https://stepik.org/course/173638/promo?search=7898880739'>Stepik BI-аналитик</a>\n\n"
    "<a href='https://stepik.org/course/119507/promo?search=7898880745'>Stepik Профессия: Аналитик данных</a>\n\n"
    "<a href='https://stepik.org/course/83415/promo?search=7898880746'>Stepik Тренажер по продуктовой аналитике</a>\n\n"
    "<a href='https://stepik.org/course/63054/syllabus'>Stepik Интерактивный тренажер по SQL</a>\n\n"
    "<a href='https://stepik.org/course/95702/promo?search=7899568865'>Stepik Art of soft skills: гибкие навыки для жизни и учебы</a>\n\n"
    "<a href='https://stepik.org/course/105225/promo?search=7899568863'>Stepik Soft skills: незаменимые жизненные навыки</a>\n\n"
    "Выбери понравившиеся курсы из списка, пройди их и возвращайся сюда. "
    "Тебя ждёт тест, который покажет, готов ли ты к стажировке."
)

def da_education1_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="da_education")],
        [types.InlineKeyboardButton(text="🚀 Пройти тест", callback_data="da_edu_test")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])

@da_education1.callback_query(F.data == "da_education1")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(
            DA_education1_CAPTION,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=False,
            reply_markup=da_education1_back_kb()
        )
    except Exception:
        await callback.message.answer(
            DA_education1_CAPTION,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=False,
            reply_markup=da_education1_back_kb()
        )
