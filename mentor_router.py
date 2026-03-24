# mentor_router.py
# mentor_router.py
import datetime
from pathlib import Path

import aiosqlite
from aiogram import Router, types, F
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramBadRequest

mentor_router = Router()

# --- Путь к БД (рядом с проектом) ---
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "db.db"

# --- Медиа ---
# ⚠️ Замените на реальный file_id или HTTPS-URL
PHOTO_MENTOR = "AgACAgIAAxkBAAO3aLag3HQWG92VCQdRFIohTjgChCkAAoQEMhv3X7BJ1cehKrdMf2cBAAMCAAN5AAM2BA"


# ===================== DB helpers =====================

DDL_MENTOR = """
CREATE TABLE IF NOT EXISTS mentor_requests (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     INTEGER,
    phone       TEXT,
    name        TEXT,
    username    TEXT,
    payload     TEXT,              -- исходный текст, если номер прислали текстом
    created_at  TEXT               -- ISO-время
);
"""

async def _ensure_table():
    async with aiosqlite.connect(DB_PATH, timeout=30) as db:
        await db.execute("PRAGMA busy_timeout=30000;")
        await db.execute("PRAGMA journal_mode=WAL;")
        await db.executescript(DDL_MENTOR)
        await db.commit()

async def save_lead(*, user_id: int, phone: str | None, name: str | None,
                    username: str | None, payload: str | None) -> None:
    """Сохранить лид в mentor_requests."""
    await _ensure_table()
    now = datetime.datetime.now().isoformat(sep=" ", timespec="seconds")
    async with aiosqlite.connect(DB_PATH, timeout=30) as db:
        await db.execute("PRAGMA busy_timeout=30000;")
        await db.execute(
            """
            INSERT INTO mentor_requests (user_id, phone, name, username, payload, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, phone or "", name or "", username or "", payload or "", now)
        )
        await db.commit()


# ===================== UI helpers =====================

def mentor_back_kb() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="⬅️ Назад", callback_data="name")],
        [types.InlineKeyboardButton(text="🏠 Главное меню", callback_data="back_main")],
    ])

def contact_kb() -> types.ReplyKeyboardMarkup:
    # системная кнопка, которая запрашивает контакт пользователя
    return types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text="📱 Отправить номер", request_contact=True)],
            [types.KeyboardButton(text="Отмена")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder="Введите номер и имя/ник или отправьте контакт"
    )


# ===================== Handlers =====================

@mentor_router.callback_query(F.data == "Mentor")
async def choose_mentor(callback: types.CallbackQuery) -> None:
    await callback.answer()

    caption = (
        "👨‍🏫 Оставьте, пожалуйста, <b>номер телефона</b> и <b>имя или никнейм Telegram</b>, "
        "и мы с вами свяжемся.\n\n"
        "Можно:\n"
        "• Нажать кнопку «📱 Отправить номер» ниже\n"
        "• Или ответить сообщением в формате: <i>+99890******* Имя</i>"
    )

    media = types.InputMediaPhoto(media=PHOTO_MENTOR, caption=caption, parse_mode=ParseMode.HTML)
    try:
        await callback.message.edit_media(media=media, reply_markup=mentor_back_kb())
    except TelegramBadRequest:
        await callback.message.answer_photo(
            photo=PHOTO_MENTOR, caption=caption, parse_mode=ParseMode.HTML, reply_markup=mentor_back_kb()
        )

    # Покажем клавиатуру для отправки контакта
    await callback.message.answer(
        "⬇️ Нажмите, чтобы отправить номер, или введите номер и имя/ник текстом:",
        reply_markup=contact_kb()
    )


@mentor_router.message(F.contact)
async def on_contact(message: types.Message):
    phone = message.contact.phone_number
    contact_name = " ".join(filter(None, [message.contact.first_name, message.contact.last_name])) or ""
    username = f"@{message.from_user.username}" if message.from_user and message.from_user.username else ""

    # Сохраняем лид
    await save_lead(
        user_id=message.from_user.id,
        phone=phone,
        name=contact_name,
        username=username,
        payload=None
    )

    text = (
        "<b>Спасибо!</b> Мы получили ваши данные.\n\n"
        f"📞 Номер: <code>{phone}</code>\n"
        f"👤 Имя из контакта: {contact_name or '—'}\n"
        f"🔗 Ник: {username or '—'}\n\n"
        "Мы свяжемся с вами в ближайшее время."
    )
    await message.answer(text, parse_mode=ParseMode.HTML, reply_markup=types.ReplyKeyboardRemove())


@mentor_router.message(F.text.regexp(r"\+?\d[\d\s\-\(\)]{6,}"))
async def on_text_lead(message: types.Message):
    # Пользователь прислал номер текстом (хоть какой-то формат похожий на номер)
    raw = message.text.strip()
    username = f"@{message.from_user.username}" if message.from_user and message.from_user.username else ""

    # Можно попытаться «вытащить» имя из хвоста строки, но оставим весь текст в payload
    await save_lead(
        user_id=message.from_user.id,
        phone=None,
        name=None,
        username=username,
        payload=raw
    )

    await message.answer(
        "<b>Спасибо!</b> Мы получили ваши данные.\n\n"
        f"📝 Сообщение: <code>{raw}</code>\n"
        f"🔗 Ник: {username or '—'}\n\n"
        "Мы свяжемся с вами в ближайшее время.",
        parse_mode=ParseMode.HTML,
        reply_markup=types.ReplyKeyboardRemove()
    )


@mentor_router.message(F.text.casefold() == "отмена")
async def mentor_cancel(message: types.Message):
    await message.answer(
        "Отменено. Если передумаете — нажмите «Написать ментору?» снова.",
        reply_markup=types.ReplyKeyboardRemove()
    )
