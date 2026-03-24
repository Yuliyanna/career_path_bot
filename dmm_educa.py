from aiogram import Router, types, F
from aiogram.enums import ParseMode

dmm_educa = Router()

DMM_educa_CAPTION = (
    "<b>🚀 Карьерные ступени в Digital-маркетинге</b>\n\n"
    "<b>Стажёр (Intern)</b>\n\n"
    "- Помогает специалистам: собирает данные, делает отчёты\n"
    "- Настраивает простые объявления, постит контент\n"
    "- Изучает рекламные кабинеты и аналитику\n"
    "- Учится работать в команде\n\n"
    "<b>Junior Digital-маркетолог</b>\n\n"
    "- Ведёт отдельные кампании или соцсети\n"
    "- Анализирует эффективность (CTR, CPC, трафик)\n"
    "- Работает с контентом, рекламой и аналитикой\n"
    "- Осваивает инструменты: Google Ads, Meta Ads, Google Analytics\n\n"
    "<b>Middle / Digital-маркетолог</b>\n\n"
    "- Разрабатывает стратегии продвижения\n"
    "- Настраивает рекламу, планирует бюджеты\n"
    "- Координирует подрядчиков (дизайнеров, копирайтеров, аналитиков)\n"
    "- Анализирует эффективность и предлагает улучшения\n\n"
    "<b>Senior Digital-маркетолог / Digital Strategist</b>\n\n"
    "- Разрабатывает digital-стратегию для бренда\n"
    "- Планирует маркетинговые воронки и customer journey\n"
    "- Руководит командой специалистов\n"
    "- Оптимизирует каналы продвижения под KPI бизнеса\n"
    "- Работает с аналитикой и ROI\n\n"
    "<b>Head of Digital / Marketing Lead / CMO</b>\n\n"
    "- Формирует digital-стратегию компании\n"
    "- Управляет бюджетами, командами, подрядчиками\n"
    "- Контролирует результаты по всем каналам (SEO, SMM, Ads, CRM, контент)\n"
    "- Отвечает за рост продаж, узнаваемость бренда и бизнес-метрики\n\n"
)


def dmm_educa_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="dmm_educ")],
        [types.InlineKeyboardButton(text="🚀 Продолжить", callback_data="dmm_educat")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])


@dmm_educa.callback_query(F.data == "dmm_educa")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(
            DMM_educa_CAPTION, parse_mode=ParseMode.HTML, reply_markup=dmm_educa_back_kb()
        )
    except Exception:
        await callback.message.answer(
            DMM_educa_CAPTION, parse_mode=ParseMode.HTML, reply_markup=dmm_educa_back_kb()
        )
