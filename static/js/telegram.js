// Inside Telegram: follow its light/dark theme and tell Telegram the page is ready.
// In a normal browser window.Telegram.WebApp has no initData, and the CSS media query handles the theme.
(function () {
  var tg = window.Telegram && window.Telegram.WebApp;
  if (!tg || !tg.initData) return;

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", tg.colorScheme === "dark" ? "dark" : "light");
  }

  applyTheme();
  tg.onEvent("themeChanged", applyTheme);
  tg.ready();
  tg.expand();

  // Once per session: send the signed initData to the server, which checks Telegram's signature
  // (bot/webapp.py). initDataUnsafe is never sent or trusted. A failure changes nothing on the page.
  var done = false;
  try { done = sessionStorage.getItem("gb-tg-auth") === "1"; } catch (e) {}
  var csrf = document.querySelector('meta[name="csrf-token"]');
  if (done || !window.fetch || !csrf) return;
  fetch("/tg/auth/", {
    method: "POST",
    credentials: "same-origin",
    headers: {"Content-Type": "application/x-www-form-urlencoded", "X-CSRFToken": csrf.content},
    body: "init_data=" + encodeURIComponent(tg.initData)
  }).then(function (r) {
    if (r.ok) { try { sessionStorage.setItem("gb-tg-auth", "1"); } catch (e) {} }
  }).catch(function () {});
})();
