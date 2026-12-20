from django.conf import settings
from django.db import models


class BotChat(models.Model):
    """The language a Telegram chat chose with the "🌐 Til" button (F9, TZ §4).

    Only the chat id and the language are kept: nothing else about the person (TZ §7: collect personal data
    only when needed). A chat that never chose a language has no row; then the language comes from
    Telegram's language_code of the message.

    The person can delete the row with /delete; `prune_chats` deletes it KEEP_DAYS after the language was last
    chosen (F17, TZ §7). The privacy page shows this number.
    """
    KEEP_DAYS = 365

    chat_id = models.BigIntegerField(unique=True)
    language = models.CharField(max_length=5, choices=settings.LANGUAGES)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.chat_id}: {self.language}"
