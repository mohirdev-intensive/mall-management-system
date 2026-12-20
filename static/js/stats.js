// F15 analytics: tell the server what it cannot see by itself (analytics/views.py: beacon).
// Page views are counted on the server; here only: the final search word and clicks on call / Telegram / share.
// No cookie, no id, nothing about the person: only "what" and the page language.
(function () {
  if (!navigator.sendBeacon || !window.URLSearchParams) return;
  var lang = document.documentElement.lang === "ru" ? "ru" : "uz";

  function send(fields) {
    var body = new URLSearchParams(fields);
    body.set("l", lang);
    // sendBeacon survives leaving the page (a tel: link, a result click); a failure changes nothing on the page
    try { navigator.sendBeacon("/e/", body); } catch (e) {}
  }

  // Contact clicks: tel: links (store and mall phone), the store's Telegram, the share button.
  document.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest('a[href^="tel:"], a[data-tg-link], [data-share]');
    if (!el) return;
    var kind = el.hasAttribute("data-share") ? "share"
      : (el.getAttribute("href") || "").indexOf("tel:") === 0 ? "call" : "telegram";
    var holder = el.closest("[data-store]");
    send({ t: kind, s: holder ? holder.getAttribute("data-store") : "" });
  }, true);

  var lastSent = "";
  function sendSearch(input) {
    var word = input.value.trim();
    if (word.length < 2 || word === lastSent) return;
    lastSent = word;
    send({ t: "search", q: word.slice(0, 60) });
  }

  // Array.prototype.forEach: NodeList.forEach is missing in old Android WebViews that do have sendBeacon
  Array.prototype.forEach.call(document.querySelectorAll('form[role="search"]'), function (form) {
    var input = form.querySelector('input[name="q"]');
    if (!input) return;
    if (!form.hasAttribute("hx-get")) {
      // home / header box: the word is final when the form is sent to the catalog
      form.addEventListener("submit", function () { sendSearch(input); });
      return;
    }
    // Catalog live search: HTMX asks the server every 300 ms while typing ("ki", "kiy", "kiyim"),
    // so the word is counted once, when the visitor is done with it: Enter, leaving the box (on a phone
    // the keyboard closes), opening a result, or leaving the page.
    // A word the page opened with is not counted again: it came from the home box (counted there), a bot
    // button (counted by the bot), a shared link or "back" (not counted at all). Searches with JavaScript off
    // are not counted either: an accepted gap for a simple report.
    lastSent = input.value.trim();
    form.addEventListener("submit", function () { sendSearch(input); });
    input.addEventListener("blur", function () { sendSearch(input); });
    var results = document.getElementById("results");
    if (results) results.addEventListener("click", function (e) {
      if (e.target.closest && e.target.closest("a")) sendSearch(input);
    }, true);
    document.addEventListener("visibilitychange", function () {
      if (document.visibilityState === "hidden") sendSearch(input);
    });
  });
})();
