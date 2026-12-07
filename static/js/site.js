(function () {
  var btn = document.querySelector(".menu-btn"), nav = document.getElementById("nav");
  if (btn && nav) btn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open ? "true" : "false");
  });
  var q = document.getElementById("search");
  if (q) {
    var norm = function (s) { return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); };
    q.addEventListener("input", function () {
      var term = norm(q.value.trim()), shown = 0;
      document.querySelectorAll(".key").forEach(function (k) {
        var hit = !term || norm(k.textContent + " " + k.dataset.kw).indexOf(term) > -1;
        k.parentElement.hidden = !hit; if (hit) shown++;
      });
      document.getElementById("no-results").hidden = shown > 0;
    });
  }
  var c = document.getElementById("cookie-settings");
  if (c) c.addEventListener("click", function () {
    window.googlefc = window.googlefc || {};
    window.googlefc.callbackQueue = window.googlefc.callbackQueue || [];
    window.googlefc.callbackQueue.push(window.googlefc.showRevocationMessage);
  });
})();
