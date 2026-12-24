// Google Analytics loads only after the visitor accepts (EU consent rules).
// The choice is kept in localStorage; "Cookie settings" in the footer reopens the banner.
(function () {
  "use strict";
  var GA_ID = "G-0CTZKVTJ6R";
  var KEY = "heedly-consent";

  function read() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  function save(value) {
    try { localStorage.setItem(KEY, value); } catch (e) {}
  }

  var loaded = false;
  function loadAnalytics() {
    window["ga-disable-" + GA_ID] = false;
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", GA_ID, { anonymize_ip: true });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    document.head.appendChild(s);
  }

  // Changing one's mind has to work as well as accepting: stop measuring now
  // and remove the cookies already set.
  function forget() {
    window["ga-disable-" + GA_ID] = true;
    document.cookie.split(";").forEach(function (pair) {
      var name = pair.split("=")[0].trim();
      if (name.indexOf("_ga") !== 0) return;
      var host = location.hostname;
      ["", "; domain=" + host, "; domain=." + host].forEach(function (domain) {
        ["/", "/heedly/"].forEach(function (path) {
          document.cookie = name + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=" + path + domain;
        });
      });
    });
  }

  function hide(banner) {
    if (banner && banner.parentNode) banner.parentNode.removeChild(banner);
  }

  function showBanner() {
    if (document.querySelector(".sv-consent")) return;
    var banner = document.createElement("div");
    banner.className = "sv-region sv-consent";
    banner.setAttribute("role", "dialog");
    banner.setAttribute("aria-label", "Cookie consent");
    banner.innerHTML =
      '<p>We use Google Analytics cookies to measure visits to this site, only if you accept.</p>' +
      '<div class="sv-consent-actions">' +
      '<button type="button" class="sv-btn sv-secondary" data-consent-choice="denied">Refuse</button>' +
      '<button type="button" class="sv-btn" data-consent-choice="granted">Accept</button>' +
      "</div>";
    banner.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest("[data-consent-choice]") : null;
      if (!btn) return;
      var choice = btn.getAttribute("data-consent-choice");
      save(choice);
      hide(banner);
      if (choice === "granted") loadAnalytics();
      else forget();
    });
    document.body.appendChild(banner);
  }

  function init() {
    var choice = read();
    if (choice === "granted") loadAnalytics();
    else if (choice !== "denied") showBanner();
    // Count clicks to the App Store listing (only when analytics was accepted).
    document.addEventListener("click", function (e) {
      var app = e.target.closest ? e.target.closest("[data-app-link]") : null;
      if (!app || !loaded || typeof window.gtag !== "function") return;
      window.gtag("event", "app_store_click", {
        link_placement: app.getAttribute("data-app-link"),
        page_path: location.pathname,
        transport_type: "beacon"
      });
    });
    document.addEventListener("click", function (e) {
      var link = e.target.closest ? e.target.closest("[data-consent-reopen]") : null;
      if (!link) return;
      e.preventDefault();
      showBanner();
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
