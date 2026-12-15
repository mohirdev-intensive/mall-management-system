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
})();
