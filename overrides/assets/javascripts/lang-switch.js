// Keep the reader on the same page when switching language.
// Both languages use identical page paths, so only the language prefix changes.
(function () {
  function rewrite() {
    var match = location.pathname.match(/^(.*?\/)(en|tr)(\/.*)$/);
    if (!match) return;
    var base = match[1];
    var rest = match[3] + location.hash;
    document.querySelectorAll(".md-select a[hreflang]").forEach(function (link) {
      var lang = link.getAttribute("hreflang");
      if (lang === "en" || lang === "tr") {
        link.setAttribute("href", base + lang + rest);
      }
    });
  }
  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(rewrite);
  } else {
    document.addEventListener("DOMContentLoaded", rewrite);
  }
  window.addEventListener("hashchange", rewrite);
})();
