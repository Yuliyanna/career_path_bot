from aiogram import Router, types, F
from aiogram.enums import ParseMode

dmm_educat = Router()

DMM_educat_CAPTION = (
    "<b>Хочешь стать Digital-маркетологом?</b>\n"
    "Тогда тебе придется потрудиться!\n"
    "Первый этап — это стажировка. Но чтобы на неё выйти, тебе придётся приложить ещё чуть-чуть усилий.\n"
    "Нажми на кнопку „Продолжить“ — там тебя ждут ссылки на бесплатные курсы. Пройди это обучение.\n"
    "И тогда ты точно сможешь попасть на стажировку Digital-маркетологом.\n"

)


def dmm_educat_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="dmm_educa")],
        [types.InlineKeyboardButton(text="🚀 Продолжить", callback_data="dmm_educati")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])


@dmm_educat.callback_query(F.data == "da_educat")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(
            DMM_educat_CAPTION, parse_mode=ParseMode.HTML, reply_markup=dmm_educat_back_kb()
        )
    except Exception:
        await callback.message.answer(
            DMM_educat_CAPTION, parse_mode=ParseMode.HTML, reply_markup=dmm_educat_back_kb()
        )
