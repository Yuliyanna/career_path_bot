from aiogram import Router, types, F
from aiogram.enums import ParseMode
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

dmm_edu_test = Router()

# =================== Настройка треков ===================
TRACKS = ("BD", "HD", "SS")
TRACK_IN = {
    "BD": "База знаний",
    "HD": "Hard skills",
    "SS": "Soft skills"
}

TRACK_INFO = {
    "BD": "Базовыми знаниями маркетинга.",
    "HD": "Hard skills — это конкретные, измеримые профессиональные навыки.",
    "SS": "Soft skills — это универсальные личные качества, компетенции и навыки общения."
}

# =================== Вопросы ===================
QUESTIONS_BD = [
    {
        "q": "Что такое маркетинг?",
        "options": ["Продажа товаров и услуг"
, "Исследование рынка, привлечение и удержание клиентов",
 "Создание рекламы",
 "Производство продукта"],
        "correct": 1
    },
    {
        "q": "Что такое целевая аудитория?",
        "options": ["Все пользователи интернета",
"Люди, случайно увидевшие рекламу",
"Группа людей, для которых предназначен продукт",
"Сотрудники компании"],
        "correct": 2
    },
    {
        "q": "Что означает аббревиатура USP (Unique Selling Proposition)?",
        "options": ["Универсальный слоган продукта",
"Уникальное торговое предложение",
" Успешная стратегия продаж",
"Уровень сервиса продукта"],
        "correct": 1
    },
    {
        "q": "Какой из инструментов относится к digital-маркетингу?",
        "options": ["Телевизионная реклама",
"Наружная реклама",
"Реклама в Google и соцсетях",
"Баннеры на улице"],
        "correct": 2
    },
    {
        "q": "Что такое бренд?",
        "options": ["Название компании",
"Только логотип и дизайн",
"Восприятие компании и её ценностей в глазах клиента",
"Отдел маркетинга"],
        "correct": 2
    },
    {
        "q": "Что такое воронка продаж?",
        "options": ["Список всех клиентов",
"Этапы пути клиента — от интереса до покупки",
"Метод увеличения бюджета",
"Место, где хранятся заказы"],
        "correct": 1
    },
    {
        "q": "Что показывает показатель CTR (Click-Through Rate)?",
        "options": ["Количество покупок",
"Долю кликов от всех показов",
"Уровень отказов",
"Среднюю цену за клик"],
        "correct": 1
    },
    {
        "q": "Что такое позиционирование бренда?",
        "options": ["Расположение офиса компании",
"Место бренда в сознании потребителя относительно конкурентов", "Размер бюджета на рекламу",
"Доля рынка"],
        "correct": 1
    },
    {
        "q": "Какой шаг идёт первым при создании маркетинговой стратегии?",
        "options": ["Запуск рекламы",
"Анализ рынка и аудитории",
"Создание баннеров",
"Подбор бюджета"],
        "correct": 1
    },
    {
        "q": "Что такое LTV (Lifetime Value)?",
        "options": ["Стоимость привлечения клиента",
"Доход, который клиент приносит за всё время взаимодействия с брендом",
"Время жизни продукта",
"Расход на рекламу"],
        "correct": 1
    }
]

QUESTIONS_HD = [
    {
        "q": "Что такое CPC в digital-маркетинге?",
        "options": ["Стоимость одного клика по объявлению",
"Количество показов рекламы",
"Цена за тысячу показов",
"Количество конверсий"],
        "correct": 0
    },
    {
        "q": "Какой инструмент чаще всего используют для анализа трафика сайта?",
        "options": ["Google Analytics",
"Photoshop",
"Telegram Ads",
"Excel"],
        "correct": 0
    },
    {
        "q": "Что делает пиксель Facebook (Meta Pixel)?",
        "options": ["Увеличивает видимость поста",
"Собирает данные о поведении пользователей для ремаркетинга",
"Меняет шрифт в рекламе",
"Отображает баннеры на сайте"],
        "correct": 1
    },
    {
        "q": "Что такое CTR (Click-Through Rate)?",
        "options": ["Количество продаж",
"Процент кликов от всех показов",
"Количество просмотров",
"Средняя цена за клик"],
        "correct": 1
    },
    {
        "q": "Какой инструмент используют для настройки рекламы в Google?",
        "options": ["Google Ads",
"Google Drive",
"Google Trends",
"YouTube Studio"],
        "correct": 0
    }
]

QUESTIONS_SS = [
    {
        "q": "Что такое коммуникабельность для маркетолога?",
        "options": [
            "Умение красиво писать тексты",
"Умение работать с аналитикой",
"Умение ясно излагать мысли и слушать других",
"Умение быстро печатать"
        ],
        "correct": 2
    },
    {
        "q": "Как лучше всего реагировать на конструктивную критику от руководителя?",
        "options": [
            "Обижаться и спорить",
"Слушать, анализировать и делать выводы",
"Игнорировать замечания",
"Сразу просить заменить руководителя"
        ],
        "correct": 1
    },
    {
        "q": "Что помогает Digital-маркетологу эффективно работать в команде?",
        "options": [
            "Конкурировать с коллегами",
"Умение делиться идеями и договариваться",
"Работать в одиночку",
"Делегировать все задачи"
        ],
        "correct": 1
    },
    {
        "q": "Почему важно развивать эмоциональный интеллект (EQ)?",
        "options": [
            "Чтобы понимать свои и чужие эмоции и эффективно общаться",
"Чтобы быстрее считать ROI",
"Чтобы запоминать больше данных",
"Чтобы улучшить дизайн"
        ],
        "correct": 0
    },
    {
        "q": "Как Digital-маркетолог может управлять своим временем?",
        "options": [
            "Делать всё сразу",
"Работать без перерывов",
"Использовать планирование и приоритизацию задач",
"Делать только лёгкие задания"
        ],
        "correct": 2
    }
]


ALL_QUESTIONS: list[tuple[str, dict]] = []
ALL_QUESTIONS += [("BD", q) for q in QUESTIONS_BD]
ALL_QUESTIONS += [("HD", q) for q in QUESTIONS_HD]
ALL_QUESTIONS += [("SS", q) for q in QUESTIONS_SS]

# =================== FSM для теста ===================
class TestStates(StatesGroup):
    TRACK_INDEX = State()
    QUESTION_INDEX = State()
    SCORES = State()

# =================== Кнопки ===================
def build_answer_kb(options: list[str], prefix: str = "answer") -> types.InlineKeyboardMarkup:
    inline_keyboard = [[types.InlineKeyboardButton(text=opt, callback_data=f"{prefix}:{idx}")]
                       for idx, opt in enumerate(options)]
    return types.InlineKeyboardMarkup(inline_keyboard=inline_keyboard)

def result_kb() -> types.InlineKeyboardMarkup:
    inline_keyboard = [
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
        [types.InlineKeyboardButton(text="🔄 Пройти тест заново", callback_data="dmm_edu_test_restart")]
    ]
    return types.InlineKeyboardMarkup(inline_keyboard=inline_keyboard)

# =================== Вспомогательные функции ===================
def calculate_percentage(scores: dict[str, int], total_questions: int) -> dict[str, float]:
    percentages = {}
    for track, score in scores.items():
        percentages[track] = round((score / total_questions) * 100, 2) if total_questions > 0 else 0
    return percentages

def winners(scores: dict[str, int]) -> list[str]:
    if not scores:
        return []
    max_v = max(scores.values())
    return [k for k, v in scores.items() if v == max_v and max_v > 0]

def format_result(scores: dict[str, int], total_questions: int) -> str:
    percentages = calculate_percentage(scores, total_questions)
    result = "<b>Результат теста</b>\n\n"
    for track in TRACKS:
        result += f"{TRACK_IN[track]}: {percentages.get(track, 0)}%\n"
    ws = winners(scores)
    if ws:
        details = "\n".join(f"• <b>{w}</b>: {TRACK_INFO[w]}" for w in ws)
        result += f"\nЛучше всего у тебя с:\n{details}"
    return result

# =================== Начало теста ===================
@dmm_edu_test.callback_query(F.data == "dmm_edu_test")
async def start_test(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_data({
        "track_index": 0,
        "question_index": 0,
        "scores": {t: 0 for t in TRACKS}
    })
    await ask_question(callback, state)

async def ask_question(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    track_index = data["track_index"]
    question_index = data["question_index"]
    scores = data["scores"]

    if track_index >= len(TRACKS):
        # Все треки пройдены
        text = format_result(scores, sum(len([q for t, q in ALL_QUESTIONS if t == track]) for track in TRACKS))
        await callback.message.edit_text(text, parse_mode=ParseMode.HTML, reply_markup=result_kb())
        await state.clear()
        return

    track = TRACKS[track_index]
    questions = [q for t, q in ALL_QUESTIONS if t == track]

    if question_index >= len(questions):
        # Переходим к следующему треку
        await state.update_data({"track_index": track_index + 1, "question_index": 0})
        await ask_question(callback, state)
        return

    question = questions[question_index]
    text = f"<b>Вопрос:</b> {question['q']}"
    await callback.message.edit_text(
        text,
        parse_mode=ParseMode.HTML,
        reply_markup=build_answer_kb(question['options'], prefix=f"answer:{track_index}:{question_index}")
    )

# =================== Обработка ответов ===================
@dmm_edu_test.callback_query(F.data.startswith("answer:"))
async def handle_answer(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    track_index = data["track_index"]
    question_index = data["question_index"]
    scores = data["scores"]

    parts = callback.data.split(":")
    selected = int(parts[3])
    track = TRACKS[track_index]
    question = [q for t, q in ALL_QUESTIONS if t == track][question_index]

    if selected == question["correct"]:
        scores[track] += 1

    await state.update_data({
        "question_index": question_index + 1,
        "scores": scores
    })
    await ask_question(callback, state)

# =================== Кнопка повторного прохождения ===================
@dmm_edu_test.callback_query(F.data == "dmm_edu_test_restart")
async def restart_test(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer("🔄 Тест начинается заново!")
    await state.set_data({
        "track_index": 0,
        "question_index": 0,
        "scores": {t: 0 for t in TRACKS}
    })
    await ask_question(callback, state)


