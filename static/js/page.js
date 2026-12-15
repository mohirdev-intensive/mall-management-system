// Inner pages (store card, map): share, Telegram links and the back button, in Telegram and in a browser.
(function () {
  var tg = window.Telegram && window.Telegram.WebApp;
  var inTelegram = !!(tg && tg.initData);
  var toast = document.querySelector(".toast");

  function say(text) {
    if (!toast) return;
    toast.textContent = text; toast.hidden = false;
    setTimeout(function () { toast.hidden = true; }, 2500);
  }

  // Share: Telegram's own share screen inside the Mini App; the phone's share sheet in a browser;
  // otherwise copy the link.
  document.querySelectorAll("[data-share]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var url = btn.dataset.url, text = btn.dataset.text;
      if (inTelegram) {
        tg.openTelegramLink("https://t.me/share/url?url=" + encodeURIComponent(url) + "&text=" + encodeURIComponent(text));
      } else if (navigator.share) {
        navigator.share({ title: text, url: url }).catch(function () {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () { say("Havola nusxalandi"); });
      } else {
        window.prompt("Havolani nusxalang:", url);
      }
    });
  });

  // A t.me link inside the Mini App should open the chat in Telegram, not a web page.
  if (inTelegram) {
    document.querySelectorAll("[data-tg-link]").forEach(function (a) {
      a.addEventListener("click", function (e) { e.preventDefault(); tg.openTelegramLink(a.href); });
    });
  }

  // Back: return to the search results the user came from (same site), else follow the link.
  function goBack(fallback) {
    var fromHere = document.referrer && new URL(document.referrer).origin === location.origin;
    if (fromHere && history.length > 1) history.back(); else location.href = fallback;
  }
  var back = document.querySelector("[data-back]");
  if (back) {
    back.addEventListener("click", function (e) { e.preventDefault(); goBack(back.href); });
    if (inTelegram) { tg.BackButton.show(); tg.BackButton.onClick(function () { goBack(back.href); }); }
  }
})();
