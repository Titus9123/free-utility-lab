/* Shareable calculator results via URL hash. Does not send inputs anywhere. */
(function () {
  if (!/^\/calculators\//.test(location.pathname)) return;
  var fields = Array.prototype.slice.call(document.querySelectorAll("main input, main select, main textarea")).filter(function (el) {
    if (!el.id) return false;
    var t = (el.type || "").toLowerCase();
    return t !== "hidden" && t !== "file" && t !== "button" && t !== "submit" && t !== "reset";
  });
  if (!fields.length) return;

  function applyHash() {
    var h = location.hash.replace(/^#/, "");
    if (!h || h.indexOf("=") === -1) return;
    var p = new URLSearchParams(h);
    var changed = false;
    fields.forEach(function (el) {
      if (!p.has(el.id)) return;
      var v = p.get(el.id);
      if ((el.type || "").toLowerCase() === "checkbox") el.checked = v === "1" || v === "true";
      else el.value = v;
      changed = true;
    });
    if (!changed) return;
    fields.forEach(function (el) {
      el.dispatchEvent(new Event("input", { bubbles: true }));
      el.dispatchEvent(new Event("change", { bubbles: true }));
    });
  }

  function buildHash() {
    var p = new URLSearchParams();
    fields.forEach(function (el) {
      if ((el.type || "").toLowerCase() === "checkbox") p.set(el.id, el.checked ? "1" : "0");
      else if (el.value !== "") p.set(el.id, el.value);
    });
    return p.toString();
  }

  function shareUrl() {
    var h = buildHash();
    var url = location.origin + location.pathname + location.search + (h ? "#" + h : "");
    history.replaceState(null, "", url);
    return url;
  }

  applyHash();

  var bar = document.createElement("p");
  bar.className = "share-result";
  bar.innerHTML = '<button type="button" class="btn btn-ghost" id="ful-share-link">Copy shareable result link</button> <span class="status-msg" id="ful-share-status" role="status"></span>';
  var anchor = document.querySelector("main h1");
  if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(bar, anchor.nextSibling);
  else document.querySelector("main").appendChild(bar);

  document.getElementById("ful-share-link").addEventListener("click", function () {
    var url = shareUrl();
    var status = document.getElementById("ful-share-status");
    function done() { status.textContent = "Link copied. It reopens these inputs."; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(done).catch(function () { status.textContent = url; });
    } else {
      status.textContent = url;
    }
  });
})();
