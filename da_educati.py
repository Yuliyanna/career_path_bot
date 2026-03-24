from aiogram import Router, types, F
from aiogram.enums import ParseMode

da_educati = Router()

DA_educati_CAPTION = (
    "<b>Big Data Analyst</b>  — это специалист, который занимается анализом и обработкой больших объёмов данных, которые не могут быть обработаны традиционными методами или инструментами. Его задача — извлечь полезную информацию из данных, которые поступают с разных источников и имеют огромный объём, разнообразие и скорость.\n\n"
    "<b>Краткое описание:</b> Big Data Analyst фокусируется на обработке и хранении данных, используя инструменты для работы с большими объёмами информации.\n\n"
    "<b>Чем занимается BI-аналитик:</b>\n"
    "- Обработка больших объёмов данных: работа с данными, которые часто поступают в реальном времени (например, данные из IoT-устройств, логи веб-сайтов, данные сенсоров).\n"
    "- Использование технологий обработки Big Data: работа с Hadoop, Spark, NoSQL базами данных, Kafka и другими инструментами для обработки и хранения больших данных.\n"
    "- Анализ структурированных и неструктурированных данных: анализирует как структурированные (таблицы), так и неструктурированные данные (тексты, изображения, видео).\n"
    "- Визуализация данных: создание отчётов и графиков, чтобы представить большие объёмы данных в доступной форме.\n"
    "- Моделирование и предсказание: использование алгоритмов машинного обучения и статистики для прогнозирования трендов на основе больших данных.\n"
    "- Работа с распределёнными вычислениями: обрабатывает данные с использованием облачных платформ и распределённых вычислительных систем.\n"
    "<b>Чем отличается от других аналитиков:</b>\n"
    "- От BI-аналитика:BI-аналитик чаще всего работает с структурированными данными, создавая отчёты и визуализации, в то время как Big Data специалист работает с более сложными и объёмными данными, которые могут поступать в реальном времени и требовать параллельной обработки.\n"
)


def da_educati_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="da_educat")],
        [types.InlineKeyboardButton(text="🚀 Продолжить", callback_data="da_educatio")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])


@da_educati.callback_query(F.data == "da_educati")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(
            DA_educati_CAPTION, parse_mode=ParseMode.HTML, reply_markup=da_educati_back_kb()
        )
    except Exception:
        await callback.message.answer(
            DA_educati_CAPTION, parse_mode=ParseMode.HTML, reply_markup=da_educati_back_kb()
        )
