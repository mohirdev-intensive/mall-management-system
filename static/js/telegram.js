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

  // Once per visit: send the signed initData to the server, which checks Telegram's signature
  // (bot/webapp.py) and returns a signed token. No cookie: Telegram Web / Desktop show this page in an
  // iframe where browsers block cookies. Later requests send the token in the X-GoodBuy-TG header.
  // initDataUnsafe is never sent or trusted. A failure changes nothing on the page.
  var KEY = "gb-tg-token", token = null;
  try { token = sessionStorage.getItem(KEY); } catch (e) {}
  window.GoodBuy = window.GoodBuy || {};
  window.GoodBuy.tgHeaders = function () { return token ? {"X-GoodBuy-TG": token} : {}; };
  if (token || !window.fetch) return;
  fetch("/tg/auth/", {
    method: "POST",
    credentials: "omit",
    headers: {"Content-Type": "application/x-www-form-urlencoded"},
    body: "init_data=" + encodeURIComponent(tg.initData)
  }).then(function (r) { return r.ok ? r.json() : null; })
    .then(function (data) {
      if (!data || !data.token) return;
      token = data.token;
      try { sessionStorage.setItem(KEY, token); } catch (e) {}
    }).catch(function () {});
})();
