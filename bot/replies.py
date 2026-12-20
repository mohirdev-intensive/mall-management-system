"""What the bot says (PRD F8, TZ §4), in Uzbek or Russian (F9).

Every answer is ONE Bot API call returned in the webhook response, so there are no callback buttons
(they would need a second call, answerCallbackQuery). Buttons either send a menu text back or open
a Mini App page (web_app), which also shows the store card and the map in Telegram.

Texts are written in Uzbek and translated with gettext (locale/ru/LC_MESSAGES/django.po). The language of a
chat: the one it chose with "🌐 Til" (BotChat), else Telegram's language_code ("ru..." = Russian), else Uzbek.
"""
import logging
from html import escape as _html_escape
from urllib.parse import quote

from django.conf import settings
from django.utils import translation
from django.utils.translation import gettext as _, gettext_noop, ngettext

from analytics.models import Event
from analytics.record import record_bot
from goodbuy.i18n import lang_path
from goodbuy.ratelimit import hit
from promos.models import Promotion
from promos.templatetags.promos_tags import localdate
from stores.hours import is_open
from stores.mall import MALL, mall_info
from stores.models import Category, Floor
from stores.rent import free_units
from stores.search import search

from .models import BotChat

log = logging.getLogger(__name__)

# Menu texts in Uzbek; gettext_noop only marks them for translation, _() translates them when shown.
OPEN_BUTTON_TEXT = gettext_noop("🛍 GoodBuy ni ochish")
FIND, MAP, PROMOS, ABOUT, ADDRESS, CONTACT, RENT, LANGUAGE = (
    gettext_noop("🔍 Do'kon topish"), gettext_noop("🗺 Qavatlar xaritasi"), gettext_noop("🏷 Aksiyalar"),
    gettext_noop("ℹ️ Biz haqimizda"), gettext_noop("📍 Manzil va ish vaqti"), gettext_noop("📞 Bog'lanish"),
    gettext_noop("🏢 Ijara"), gettext_noop("🌐 Til"),
)
# The language buttons are the same in every language: each is written in its own language.
LANGUAGE_BUTTONS = {"🇺🇿 O'zbekcha": "uz", "🇷🇺 Русский": "ru"}

MAX_STORES = 5   # more rows than this do not fit one phone screen
MAX_PROMOS = 5
MAX_UNITS = 8
MAX_QUERY = 60   # same limit as the site's search box
# Messages per chat: far more than a person types, low enough that a script cannot fill the database
# or keep both web workers busy (independent review 2026-12-20)
CHAT_LIMIT, CHAT_WINDOW = 30, 60

WELCOME = gettext_noop(
    "Assalomu alaykum! 👋 <b>GoodBuy</b> — kerakli do'konni tez toping.\n\n"
    "Pastdagi menyudan tanlang yoki shunchaki yozing: <i>obuv</i>, <i>telefon</i>, <i>kofe</i>."
)


def escape(text):
    """Telegram HTML needs only < > & escaped; leaving ' as is keeps Uzbek words readable in the payload."""
    return _html_escape(str(text), quote=False)


def _url(path):
    """Full address of a site page in the chat's language: /stores/ -> https://.../ru/stores/ for Russian."""
    return settings.SITE_URL + lang_path(path)


def _app(text, path):
    """Inline button that opens a page of the site as a Mini App inside Telegram."""
    return {"text": text, "web_app": {"url": _url(path)}}


def menu_keyboard():
    """The persistent menu under the message box (TZ §4: 7 items, plus rent, F18) plus a button that opens the app."""
    return {
        "keyboard": [
            [{"text": _(OPEN_BUTTON_TEXT), "web_app": {"url": _url("/")}}],
            [{"text": _(FIND)}, {"text": _(MAP)}],
            [{"text": _(PROMOS)}, {"text": _(ABOUT)}],
            [{"text": _(ADDRESS)}, {"text": _(CONTACT)}],
            [{"text": _(RENT)}, {"text": _(LANGUAGE)}],
        ],
        "resize_keyboard": True,
        "is_persistent": True,
        "input_field_placeholder": _("Do'kon yoki mahsulot"),
    }


def _status(opens_at, closes_at):
    return _("🟢 hozir ochiq") if is_open(opens_at, closes_at) else _("🔴 hozir yopiq")


def _categories_keyboard():
    cats = [_app(c.name, f"/stores/?category={c.slug}") for c in Category.objects.all()]
    return {"inline_keyboard": [cats[i:i + 2] for i in range(0, len(cats), 2)]}


def _find():
    text = _("Do'kon nomini yoki nima kerakligini yozing, masalan: <i>krossovka</i>, <i>atir</i>, <i>osh</i>.\n"
             "Yoki kategoriyani tanlang:")
    return text, _categories_keyboard()


def _map():
    floors = [_app(f.label, f"/map/?floor={f.number}") for f in Floor.objects.all()]
    return _("Qaysi qavat xaritasini ochamiz? Do'konni bosing — kartochkasi ochiladi."), {"inline_keyboard": [floors]}


def _promos():
    promos = list(Promotion.objects.current().select_related("store__floor")[:MAX_PROMOS])
    if not promos:
        return (_("Hozircha aksiya yo'q. Yangi aksiyalar shu yerda chiqadi."),
                {"inline_keyboard": [[_app(_("🛍 Do'konlar"), "/stores/")]]})
    lines = [_("🏷 <b>Hozirgi aksiyalar</b>\n")]
    for p in promos:
        where = f"{escape(p.store.name)}, {escape(p.store.floor.label)}" if p.store else _("Savdo markazi")
        until = _("%(date)sgacha") % {"date": localdate(p.ends_at, "full")}
        lines.append(f"• <b>{escape(p.title)}</b>\n  {where} · {until}")
    return "\n".join(lines), {"inline_keyboard": [[_app(_("Barcha aksiyalar"), "/promos/")]]}


def _about():
    text = _("<b>%(name)s</b> — %(floors)s qavatli savdo markazi, %(stores)s ta do'kon: kiyim, poyabzal, texnika, "
             "kafe, sovg'alar va boshqalar.\n\n<i>Demo loyiha: savdo markazi va do'konlar o'ylab topilgan.</i>") % {
        "name": MALL["name"], "floors": MALL["floors"], "stores": MALL["stores"]}
    return text, {"inline_keyboard": [[_app(_(OPEN_BUTTON_TEXT), "/")],
                                      [_app(_("Maxfiylik siyosati"), "/privacy/")]]}


def _privacy():
    """/privacy: what the bot keeps, in short; the button opens the full page (F17)."""
    text = _("🔒 Bot faqat siz tanlagan tilni va shu suhbat raqamini (chat ID) saqlaydi. Ism va telefon saqlanmaydi.\n\n"
             "O'chirish uchun /delete deb yozing.")
    return text, {"inline_keyboard": [[_app(_("Maxfiylik siyosati"), "/privacy/")]]}


def _delete(chat_id):
    """/delete: the person removes their own row. The id comes from Telegram's update, never from the text."""
    deleted, _rows = BotChat.objects.filter(chat_id=chat_id).delete()
    if deleted:
        return _("✅ Ma'lumotingiz o'chirildi: chat ID va tanlangan til. Endi til Telegram sozlamangizdan olinadi."), None
    return _("Siz haqingizda saqlangan ma'lumot yo'q."), None


def _address():
    mall = mall_info()
    hours = f"{mall['opens_at']:%H:%M}–{mall['closes_at']:%H:%M}"
    text = (_("📍 <b>Manzil:</b> %(address)s") % {"address": escape(mall["address"])} + "\n"
            + _("🕙 <b>Ish vaqti:</b> har kuni %(hours)s (%(status)s)") % {
                "hours": hours, "status": _status(mall["opens_at"], mall["closes_at"])})
    return text, {"inline_keyboard": [[_app(_("🗺 Qavat xaritasi"), "/map/")]]}


def _contact():
    text = (_("📞 <b>Telefon:</b> %(phone)s") % {"phone": MALL["phone"]} + "\n"
            + _("Do'kon bilan bog'lanish uchun uning kartochkasida «Qo'ng'iroq» yoki «Telegram» tugmasini bosing."))
    return text, {"inline_keyboard": [[_app(_("🛍 Do'konlar"), "/stores/")]]}


def _rent():
    """Free units and how to reach the administration, the bot's version of /rent/ (F18)."""
    units = free_units()
    lines, rows = [], []
    if units:
        lines.append(_("🏢 <b>Ijaraga bo'sh joylar</b>") + "\n")
        for u in units[:MAX_UNITS]:
            lines.append(f"• <b>{escape(u.label)}</b> — {escape(u.floor.label)}")
            rows.append([_app(f"📍 {u.label}, {u.floor.label}", f"/map/?unit={u.id}")])
    else:
        lines.append(_("Hozircha bo'sh joy yo'q"))
    lines.append("\n" + _("Maydon, narx va shartlarni ma'muriyat aytadi. Murojaatda joy raqamini ayting."))
    lines.append(_("📞 <b>Telefon:</b> %(phone)s") % {"phone": MALL["phone"]})
    if MALL["admin_telegram"]:
        lines.append(f"✈️ <b>Telegram:</b> @{MALL['admin_telegram']}")
        rows.append([{"text": _("✈️ Ma'muriyatga yozish"), "url": f"https://t.me/{MALL['admin_telegram']}"}])
    rows.append([_app(_("Ijaraga joylar"), "/rent/")])
    return "\n".join(lines), {"inline_keyboard": rows}


def _language():
    """Reply keyboard with the two languages; pressing one sends its text back (no callback, one call)."""
    text = "🌐 Tilni tanlang · Выберите язык"
    keyboard = {"keyboard": [[{"text": label} for label in LANGUAGE_BUTTONS]], "resize_keyboard": True,
                "one_time_keyboard": True}
    return text, keyboard


def _search(text):
    """Any other text is a search, like the site's search box (F3): store rows with card and map buttons."""
    query = text[:MAX_QUERY]
    result = search(query)
    if not result.query or len(result.query) < 2:
        return _find()
    record_bot(Event.Type.SEARCH, query=result.query, results=len(result.stores))
    if not result.stores:
        return (_("«%(query)s» bo'yicha do'kon topilmadi. Kategoriyani tanlab ko'ring:") % {"query": escape(query)},
                _categories_keyboard())
    shown = result.stores[:MAX_STORES]
    count = len(result.stores)
    found = ngettext("%(count)s ta do'kon", "%(count)s ta do'kon", count) % {"count": count}
    lines = [f"🔍 «{escape(query)}» — {found}\n"]
    rows = []
    for s in shown:
        lines.append(f"• <b>{escape(s.name)}</b> — {escape(s.category.name)}, {escape(s.floor.label)} · {_status(s.opens_at, s.closes_at)}")
        rows.append([_app(s.name, f"/stores/{s.slug}/"), _app(_("📍 Xaritada ko'rish"), f"/map/?store={s.slug}")])
    if count > MAX_STORES:
        more = count - MAX_STORES
        rows.append([_app(ngettext("Yana %(more)s ta — barchasi", "Yana %(more)s ta — barchasi", more) % {"more": more},
                          f"/stores/?q={quote(query)}")])
    return "\n".join(lines), {"inline_keyboard": rows}


# Menu handlers by their Uzbek text. A button arrives as its text in the chat's language, so _handler()
# also accepts the translation (an old keyboard in the other language keeps working too).
MENU = {FIND: _find, MAP: _map, PROMOS: _promos, ABOUT: _about, ADDRESS: _address, CONTACT: _contact, RENT: _rent,
        LANGUAGE: _language}
# Menu items that are the bot's version of a page the site counts (F15)
BOT_EVENTS = {_promos: Event.Type.PROMO_VIEW, _map: Event.Type.MAP_OPEN}


def _handler(text):
    for key, handler in MENU.items():
        for code, _name in settings.LANGUAGES:
            with translation.override(code):
                if text == _(key):
                    return handler
    return None


def chat_language(chat_id, sender):
    """Chosen language of the chat, else Telegram's language_code ("ru", "ru-RU" = Russian), else Uzbek."""
    chosen = BotChat.objects.filter(chat_id=chat_id).values_list("language", flat=True).first()
    if chosen:
        return chosen
    return "ru" if (sender.get("language_code") or "").lower().startswith("ru") else "uz"


def _too_many(chat_id):
    """True when this chat used up its messages for the minute. A broken cache table must not silence the bot."""
    try:
        return not hit("bot-chat", chat_id, CHAT_LIMIT, CHAT_WINDOW)
    except Exception:  # noqa: BLE001
        log.exception("bot: rate limit check failed")
        return False


def reply_to(update: dict):
    """Return the Bot API call (as a dict) to send back for this update, or None.

    Only private text messages are answered, at most CHAT_LIMIT a minute per chat; the rest get no answer.
    """
    message = update.get("message") or {}
    chat = message.get("chat") or {}
    text = (message.get("text") or "").strip()
    if not text or chat.get("type") != "private" or _too_many(chat["id"]):
        return None

    if text in LANGUAGE_BUTTONS:  # the chat chose a language: remember it and show the menu in it
        language = LANGUAGE_BUTTONS[text]
        BotChat.objects.update_or_create(chat_id=chat["id"], defaults={"language": language})
    else:
        language = chat_language(chat["id"], message.get("from") or {})

    with translation.override(language):
        command = text.split()[0].split("@")[0]
        if command == "/start" or text in LANGUAGE_BUTTONS:
            body, markup = _(WELCOME), menu_keyboard()
        elif command == "/menu":
            body, markup = _("Menyu pastda 👇"), menu_keyboard()
        elif command == "/privacy":
            body, markup = _privacy()
        elif command == "/delete":
            body, markup = _delete(chat["id"])
        elif handler := _handler(text):
            body, markup = handler()
            if handler in BOT_EVENTS:
                record_bot(BOT_EVENTS[handler])
        else:
            body, markup = _search(text)

    answer = {"method": "sendMessage", "chat_id": chat["id"], "text": body, "parse_mode": "HTML",
              "link_preview_options": {"is_disabled": True}}
    if markup:
        answer["reply_markup"] = markup
    return answer
