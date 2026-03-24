from aiogram import Router, types, F
from aiogram.enums import ParseMode


dmm_edu = Router()

DMM_edu_CAPTION = (
    "<b>Направления внутри профессии</b>\n"
    "<b>SEO (Search Engine Optimization)</b> — это оптимизация сайта для поисковых систем (Google, Яндекс и др.), чтобы сайт поднимался выше в результатах поиска (SERP) и привлекал бесплатный (органический) трафик.\n"
    "<b>Краткое описание:</b> Результат работы SEO — рост посещаемости сайта, больше клиентов и продаж без платной рекламы.\n"
    "<b>Чем занимается маркетинговый аналитик:</b>\n"
    "Подбирает ключевые слова и оптимизирует под них сайт\n"
    "Улучшает тексты, заголовки, мета-теги\n"
    "Настраивает внутреннюю структуру и ссылки на сайте\n"
    "Работает с внешними ссылками и упоминаниями (ссылочное продвижение)\n"
    "Следит за техническим состоянием сайта (скорость, мобильность, индексация)\n"
    "Анализирует позиции, конкурентов и трафик через аналитические сервисы\n"
    "Контекстная реклама — это объявления, которые показываются пользователю в поисковых системах (Google, Яндекс) и на сайтах-партнёрах в зависимости от его запроса или интересов.\n"
    "Чем занимается специалист по контекстной рекламе:\n"
    "Подбирает ключевые слова (по каким запросам показывать рекламу)\n"
    "Создаёт и настраивает рекламные кампании в Google Ads / Яндекс.Директ\n"
    "Пишет рекламные тексты и подбирает креативы (баннеры, картинки)\n"
    "Настраивает таргетинг (география, интересы, устройства, время показов)\n"
    "Следит за бюджетом и стоимостью клика (CPC, CPA)\n"
    "Анализирует эффективность (CTR, конверсии, ROI) и оптимизирует кампании\n"
)

def dmm_edu_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="DMM")],
        [types.InlineKeyboardButton(text="🚀Продолжить", callback_data="dmm_educ")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])

@dmm_edu.callback_query(F.data == "dmm_edu")
async def show_da(callback: types.CallbackQuery) -> None:
    await callback.answer()
    try:
        await callback.message.edit_text(DMM_edu_CAPTION, parse_mode=ParseMode.HTML, reply_markup=dmm_edu_back_kb())
    except Exception:
        await callback.message.answer(
            DMM_edu_CAPTION, parse_mode=ParseMode.HTML, reply_markup=dmm_edu_back_kb()
        )
