"""What the bot says (PRD F8, TZ §4). Kept apart from the view so it is easy to test and to translate (F9).

Every answer is ONE Bot API call returned in the webhook response, so there are no callback buttons
(they would need a second call, answerCallbackQuery). Buttons either send a menu text back or open
a Mini App page (web_app), which also shows the store card and the map in Telegram.
"""
from html import escape as _html_escape
from urllib.parse import quote

from django.conf import settings
from django.utils import timezone

from promos.models import Promotion
from promos.templatetags.promos_tags import uzdate
from stores.hours import is_open
from stores.mall import MALL
from stores.models import Category, Floor
from stores.search import search

OPEN_BUTTON_TEXT = "🛍 GoodBuy ni ochish"
FIND, MAP, PROMOS, ABOUT, ADDRESS, CONTACT, LANGUAGE = (
    "🔍 Do'kon topish", "🗺 Qavatlar xaritasi", "🏷 Aksiyalar", "ℹ️ Biz haqimizda",
    "📍 Manzil va ish vaqti", "📞 Bog'lanish", "🌐 Til",
)
MAX_STORES = 5   # more rows than this do not fit one phone screen
MAX_PROMOS = 5
MAX_QUERY = 60   # same limit as the site's search box

WELCOME = (
    "Assalomu alaykum! 👋 <b>GoodBuy</b> — kerakli do'konni tez toping.\n\n"
    "Pastdagi menyudan tanlang yoki shunchaki yozing: <i>obuv</i>, <i>telefon</i>, <i>kofe</i>."
)
FIND_HINT = ("Do'kon nomini yoki nima kerakligini yozing, masalan: <i>krossovka</i>, <i>atir</i>, <i>osh</i>.\n"
             "Yoki kategoriyani tanlang:")
LANGUAGE_TEXT = ("Hozircha bot o'zbek (lotin) tilida. Kirill va rus tillari keyingi yangilanishda qo'shiladi.\n"
                 "Qidiruv esa hozir ham ruscha va kirillcha so'zlarni tushunadi: <i>обувь</i>, <i>кийим</i>.")


def escape(text):
    """Telegram HTML needs only < > & escaped; leaving ' as is keeps Uzbek words readable in the payload."""
    return _html_escape(str(text), quote=False)


def _url(path):
    return settings.SITE_URL + path


def _app(text, path):
    """Inline button that opens a page of the site as a Mini App inside Telegram."""
    return {"text": text, "web_app": {"url": _url(path)}}


def menu_keyboard():
    """The persistent menu under the message box (TZ §4: 7 items) plus a button that opens the app."""
    return {
        "keyboard": [
            [{"text": OPEN_BUTTON_TEXT, "web_app": {"url": _url("/")}}],
            [{"text": FIND}, {"text": MAP}],
            [{"text": PROMOS}, {"text": ABOUT}],
            [{"text": ADDRESS}, {"text": CONTACT}],
            [{"text": LANGUAGE}],
        ],
        "resize_keyboard": True,
        "is_persistent": True,
        "input_field_placeholder": "Do'kon yoki mahsulot",
    }


def _status(opens_at, closes_at):
    return "🟢 hozir ochiq" if is_open(opens_at, closes_at) else "🔴 hozir yopiq"


def _categories_keyboard():
    cats = [_app(c.name_uz, f"/stores/?category={c.slug}") for c in Category.objects.all()]
    return {"inline_keyboard": [cats[i:i + 2] for i in range(0, len(cats), 2)]}


def _find():
    return FIND_HINT, _categories_keyboard()


def _map():
    floors = [_app(f.name, f"/map/?floor={f.number}") for f in Floor.objects.all()]
    return "Qaysi qavat xaritasini ochamiz? Do'konni bosing — kartochkasi ochiladi.", {"inline_keyboard": [floors]}


def _promos():
    promos = list(Promotion.objects.current().select_related("store__floor")[:MAX_PROMOS])
    if not promos:
        return "Hozircha aksiya yo'q. Yangi aksiyalar shu yerda chiqadi.", {"inline_keyboard": [[_app("🛍 Do'konlar", "/stores/")]]}
    lines = ["🏷 <b>Hozirgi aksiyalar</b>\n"]
    for p in promos:
        where = f"{escape(p.store.name)}, {p.store.floor.name}" if p.store else "Savdo markazi"
        lines.append(f"• <b>{escape(p.title_uz)}</b>\n  {where} · {uzdate(p.ends_at, 'full')}gacha")
    return "\n".join(lines), {"inline_keyboard": [[_app("Barcha aksiyalar", "/promos/")]]}


def _about():
    text = (f"<b>{MALL['name']}</b> — {MALL['floors']} qavatli savdo markazi, {MALL['stores']} ta do'kon: kiyim, "
            "poyabzal, texnika, kafe, sovg'alar va boshqalar.\n\n"
            "<i>Demo loyiha: savdo markazi va do'konlar o'ylab topilgan.</i>")
    return text, {"inline_keyboard": [[_app(OPEN_BUTTON_TEXT, "/")]]}


def _address():
    hours = f"{MALL['opens_at']:%H:%M}–{MALL['closes_at']:%H:%M}"
    text = (f"📍 <b>Manzil:</b> {escape(MALL['address'])}\n"
            f"🕙 <b>Ish vaqti:</b> har kuni {hours} ({_status(MALL['opens_at'], MALL['closes_at'])})")
    return text, {"inline_keyboard": [[_app("🗺 Qavat xaritasi", "/map/")]]}


def _contact():
    text = (f"📞 <b>Telefon:</b> {MALL['phone']}\n"
            "Do'kon bilan bog'lanish uchun uning kartochkasida «Qo'ng'iroq» yoki «Telegram» tugmasini bosing.")
    return text, {"inline_keyboard": [[_app("🛍 Do'konlar", "/stores/")]]}


def _language():
    return LANGUAGE_TEXT, None


def _search(text):
    """Any other text is a search, like the site's search box (F3): store rows with card and map buttons."""
    query = text[:MAX_QUERY]
    result = search(query)
    if not result.query or len(result.query) < 2:
        return _find()
    if not result.stores:
        return (f"«{escape(query)}» bo'yicha do'kon topilmadi. Kategoriyani tanlab ko'ring:", _categories_keyboard())
    shown = result.stores[:MAX_STORES]
    lines = [f"🔍 «{escape(query)}» — {len(result.stores)} ta do'kon\n"]
    rows = []
    for s in shown:
        lines.append(f"• <b>{escape(s.name)}</b> — {s.category.name_uz}, {s.floor.name} · {_status(s.opens_at, s.closes_at)}")
        rows.append([_app(s.name, s.get_absolute_url()), _app("📍 Xaritada ko'rish", f"/map/?store={s.slug}")])
    if len(result.stores) > MAX_STORES:
        rows.append([_app(f"Yana {len(result.stores) - MAX_STORES} ta — barchasi", f"/stores/?q={quote(query)}")])
    return "\n".join(lines), {"inline_keyboard": rows}


MENU = {FIND: _find, MAP: _map, PROMOS: _promos, ABOUT: _about, ADDRESS: _address, CONTACT: _contact, LANGUAGE: _language}


def reply_to(update: dict):
    """Return the Bot API call (as a dict) to send back for this update, or None.

    Only private text messages are answered.
    """
    message = update.get("message") or {}
    chat = message.get("chat") or {}
    text = (message.get("text") or "").strip()
    if not text or chat.get("type") != "private":
        return None

    command = text.split()[0].split("@")[0]
    if command == "/start":
        body, markup = WELCOME, menu_keyboard()
    elif command == "/menu":
        body, markup = "Menyu pastda 👇", menu_keyboard()
    elif text in MENU:
        body, markup = MENU[text]()
    else:
        body, markup = _search(text)

    answer = {"method": "sendMessage", "chat_id": chat["id"], "text": body, "parse_mode": "HTML",
              "link_preview_options": {"is_disabled": True}}
    if markup:
        answer["reply_markup"] = markup
    return answer
