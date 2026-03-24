
from aiogram import Router, types, F
from aiogram.enums import ParseMode
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

da_edu_test = Router()

# =================== Настройка треков ===================
TRACKS = ("BD", "HD", "SS")
TRACK_IN = {
    "BD": "База знаний",
    "HD": "Hard skills",
    "SS": "Soft skills"
}

TRACK_INFO = {
    "BD": "Базовыми знаниями аналитики.",
    "HD": "Hard skills — это конкретные, измеримые профессиональные навыки.",
    "SS": "Soft skills — это универсальные личные качества, компетенции и навыки общения."
}

# =================== Вопросы ===================
QUESTIONS_BD = [
    {
        "q": "Что такое KPI?",
        "options": ["Финансовый отчёт компании", "Ключевой показатель эффективности", "Метод прогнозирования продаж",
                    "Вид диаграммы"],
        "correct": 1
    },
    {
        "q": "Какой инструмент чаще всего используют аналитики для работы с большими таблицами?",
        "options": ["PowerPoint", "Excel / Google Sheets", "Photoshop", "Word"],
        "correct": 1
    },
    {
        "q": "Что означает аббревиатура SQL?",
        "options": ["Standard Query Language", "Structured Query Language", "Statistical Quality Level",
                    "Simple Query Logic"],
        "correct": 1
    },
    {
        "q": "Для чего аналитик использует сводные таблицы (Pivot Table)?",
        "options": ["Для редактирования текста", "Для визуализации изображений", "Для агрегирования и анализа данных",
                    "Для написания кода"],
        "correct": 2
    },
    {
        "q": "Что такое A/B-тест?",
        "options": ["Сравнение двух вариантов и выбор лучшего", "Метод очистки данных", "Тип SQL-запроса",
                    "Вид отчёта в Excel"],
        "correct": 0
    },
    {
        "q": "Какой график лучше всего показывает динамику изменения показателя во времени?",
        "options": ["Круговая диаграмма", "Гистограмма", "Линейный график", "Карта"],
        "correct": 2
    },
    {
        "q": "Что такое «выбросы» в данных?",
        "options": ["Неправильно построенные графики", "Значения, сильно отличающиеся от остальных",
                    "Ошибки в SQL-запросах", "Лишние столбцы в таблице"],
        "correct": 1
    },
    {
        "q": "Какая метрика чаще всего используется для оценки прибыльности бизнеса?",
        "options": ["CTR", "ROI", "DAU", "CPM"],
        "correct": 1
    },
    {
        "q": "Что делает оператор WHERE в SQL?",
        "options": ["Создаёт новую таблицу", "Фильтрует строки по условию", "Считает сумму значений",
                    "Объединяет таблицы"],
        "correct": 1
    },
    {
        "q": "Что должен сделать аналитик в первую очередь при получении «сырых» данных?",
        "options": ["Построить график", "Очистить и проверить качество данных", "Сразу отправить отчёт руководителю",
                    "Сделать прогноз"],
        "correct": 1
    }
]

QUESTIONS_HD = [
    {
        "q": "Какой язык чаще всего используют для написания SQL-запросов?",
        "options": ["Python", "SQL", "C++", "R"],
        "correct": 1
    },
    {
        "q": "Что делает оператор JOIN в SQL?",
        "options": ["Удаляет строки", "Объединяет таблицы по ключу", "Сортирует данные", "Считает количество строк"],
        "correct": 1
    },
    {
        "q": "Какой тип данных лучше всего подходит для хранения даты и времени?",
        "options": ["VARCHAR", "BOOLEAN", "DATETIME / TIMESTAMP", "FLOAT"],
        "correct": 2
    },
    {
        "q": "Какая функция в Excel считает среднее значение?",
        "options": ["COUNT()", "SUM()", "AVERAGE()", "MID()"],
        "correct": 2
    },
    {
        "q": "Какой инструмент чаще всего используют для визуализации данных?",
        "options": ["Power BI / Tableau", "Photoshop", "Word", "AutoCAD"],
        "correct": 0
    }
]

QUESTIONS_SS = [
    {
        "q": "Что означает «критическое мышление» для аналитика?",
        "options": [
            "Всегда сомневаться во всём",
            "Умение проверять факты и делать выводы на основе данных",
            "Оценивать людей по их мнению",
            "Спорить с коллегами для доказательства своей правоты"
        ],
        "correct": 1
    },
    {
        "q": "Как аналитик должен реагировать, если не понял задачу от руководителя?",
        "options": [
            "Сделать вид, что всё понятно",
            "Сразу начать делать, как понял",
            "Уточнить детали и задать вопросы",
            "Отложить задачу на потом"
        ],
        "correct": 2
    },
    {
        "q": "Какое умение относится к «навыкам коммуникации»?",
        "options": [
            "Быстро печатать текст",
            "Уметь ясно объяснять результаты анализа коллегам",
            "Запоминать много информации",
            "Пользоваться Excel"
        ],
        "correct": 1
    },
    {
        "q": "Что помогает аналитику эффективно работать в команде?",
        "options": [
            "Игнорировать чужие мнения",
            "Работать только самостоятельно",
            "Умение слушать и учитывать идеи коллег",
            "Перекладывать задачи на других"
        ],
        "correct": 2
    },
    {
        "q": "Что самое важное в умении управлять своим временем?",
        "options": [
            "Уметь откладывать задачи",
            "Делать сразу только самые лёгкие задания",
            "Расставлять приоритеты и планировать работу",
            "Работать без отдыха"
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
        [types.InlineKeyboardButton(text="🔄 Пройти тест заново", callback_data="da_edu_test_restart")]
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
@da_edu_test.callback_query(F.data == "da_edu_test")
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
@da_edu_test.callback_query(F.data.startswith("answer:"))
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
@da_edu_test.callback_query(F.data == "da_edu_test_restart")
async def restart_test(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer("🔄 Тест начинается заново!")
    await state.set_data({
        "track_index": 0,
        "question_index": 0,
        "scores": {t: 0 for t in TRACKS}
    })
    await ask_question(callback, state)


