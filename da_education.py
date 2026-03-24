from aiogram import Router, types, F
from aiogram.enums import ParseMode

da_education = Router()

DA_education_CAPTION = (
    "<b>Хочешь стать аналитиком?</b>\n"
    "Тогда тебе придется потрудиться!\n"
    "Первый этап — это стажировка. Но чтобы на неё выйти, тебе придётся приложить ещё чуть-чуть усилий.\n"
    "Нажми на кнопку „Продолжить“ — там тебя ждут ссылки на бесплатные курсы. Пройди это обучение.\n"
    "И тогда ты точно сможешь попасть на стажировку аналитиком.\n"

)


def da_education_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="da_educatio")],
        [types.InlineKeyboardButton(text="🚀 Продолжить", callback_data="da_education1")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])


@da_education.callback_query(F.data == "da_education")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(
            DA_education_CAPTION, parse_mode=ParseMode.HTML, reply_markup=da_education_back_kb()
        )
    except Exception:
        await callback.message.answer(
            DA_education_CAPTION, parse_mode=ParseMode.HTML, reply_markup=da_education_back_kb()
        )
