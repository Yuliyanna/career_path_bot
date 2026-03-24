from aiogram import Router, types, F
from aiogram.enums import ParseMode

da_educatio = Router()

DA_educatio_CAPTION = (
    "<b>📈 Карьерные ступени аналитика данных</b>\n\n"
    "<b>Стажёр (Intern / Data Analyst Intern)</b>\n\n"
    "- Первое знакомство с профессией.\n"
    "- Помогает команде в простых задачах: выгрузка данных, подготовка таблиц, первичная визуализация.\n"
    "- Осваивает SQL, Excel, BI-инструменты, основы статистики.\n\n"
    "<b>Junior Data Analyst</b>\n\n"
    "- Выполняет простые аналитические задачи под контролем наставника.\n"
    "- Готовит отчёты и дашборды, пишет простые SQL-запросы.\n"
    "- Начинает понимать бизнес-метрики, но ещё не всегда может интерпретировать результаты глубоко.\n\n"
    "<b>Middle Data Analyst</b>\n\n"
    "- Самостоятельно ведёт проекты и задачи.\n"
    "- Умеет формулировать гипотезы, проверять их, работать с несколькими источниками данных.\n"
    "- Осваивает Python/R, углубляется в статистику и экспериментальный дизайн (A/B-тесты).\n"
    "- Может объяснить выводы бизнесу на понятном языке.\n\n"
    "<b>Senior Data Analyst</b>\n\n"
    "- Эксперт в инструментах анализа и визуализации.\n"
    "- Ведёт сложные проекты, консультирует команду и менторит младших специалистов.\n"
    "- Знает бизнес-процессы компании, умеет находить точки роста и предлагать решения.\n"
    "- Может строить прогнозные модели (ML на базовом уровне).\n\n"
    "<b>Lead Data Analyst / Head of Analytics</b>\n\n"
    "- Управляет командой аналитиков.\n"
    "- Формирует стратегию аналитики в компании, отвечает за качество данных и процессы.\n"
    "- Работает на стыке бизнеса и аналитики: доносит инсайты до топ-менеджмента.\n"
    "- Определяет приоритеты: какие метрики отслеживать, какие эксперименты запускать, какие инструменты внедрять.\n\n"
    "<b>⚖️ Параллельные ветки развития</b>\n\n"
    "- Data Engineer (упор на хранение и обработку данных).\n"
    "- Data Scientist (упор на модели и машинное обучение).\n"
    "- Product Analyst или Marketing Analyst (узкая специализация).\n"
    "- BI-аналитик (визуализация и дашборды).\n"
)


def da_educatio_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="da_educati")],
        [types.InlineKeyboardButton(text="🚀 Продолжить", callback_data="da_education")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])


@da_educatio.callback_query(F.data == "da_educatio")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(
            DA_educatio_CAPTION, parse_mode=ParseMode.HTML, reply_markup=da_educatio_back_kb()
        )
    except Exception:
        await callback.message.answer(
            DA_educatio_CAPTION, parse_mode=ParseMode.HTML, reply_markup=da_educatio_back_kb()
        )
