/* HERO_TITLE_SUGGEST_v1: as you type in the home page's Hire Talent box, suggest
   healthcare job titles. Same title list and helper code as hire-talent.html
   (field=medical). Picking one opens hire-talent.html?title=... ; Find Talent
   still submits the form the way it always has. */
(function () {
  var form = document.getElementById("talentSearch");
  var titleInput = form && form.querySelector('input[name="title"]');
  if (!titleInput) return;
  var API = "https://100xrecruiting.com/api/public/candidates/search";
  var TITLES_URL = "https://100xrecruiting.com/api/public/search-titles";
  var FIELD = "medical";
  var TITLE_WAIT = 200;
  var titleTimer = 0;
  var titleAbort = null;
  var suggest = document.createElement("ul");
  suggest.className = "mp-suggest";
  suggest.id = "heroTitleSuggest";
  suggest.hidden = true;
  form.appendChild(suggest);
  titleInput.setAttribute("aria-autocomplete", "list");
  titleInput.setAttribute("aria-controls", "heroTitleSuggest");

  function setClear() {}
  function hideSuggest() { suggest.hidden = true; suggest.textContent = ""; }
  function go(q) {
    q = String(q || "").trim();
    if (!q) { titleInput.focus(); return; }
    location.href = "hire-talent.html?title=" + encodeURIComponent(q);
  }
  function escReg(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
  function plainTitle(value) {
    var text = "";
    var fromDict = false;
    if (typeof value === "string") text = value;
    else if (value && typeof value === "object") {
      fromDict = true;
      if (typeof value.name === "string") text = value.name;
      else if (typeof value.title === "string") text = value.title;
      else if (typeof value.label === "string") text = value.label;
    }
    text = String(text || "").replace(/\s+/g, " ").trim();
    if (!text) return "";
    if (/[{[\]]/.test(text) || /['"]\s*(?:name|title)\s*['"]\s*:/i.test(text)) {
      var match = text.match(/['"]\s*(?:name|title)\s*['"]\s*:\s*['"]([^'"]+)/i);
      if (!match) return "";
      text = match[1].replace(/\s+/g, " ").trim();
      fromDict = true;
    }
    if (fromDict && text && text === text.toLowerCase()) {
      text = text.replace(/\b([a-z])/g, function (letter) { return letter.toUpperCase(); });
    }
    if (!text || text.length < 2) return "";
    if (/[{}[\]<>]/.test(text) || /['"]\s*:/.test(text)) return "";
    if (!/[A-Za-z]/.test(text)) return "";
    if (/^(null|none|undefined|nan|n\/a)$/i.test(text)) return "";
    return text.slice(0, 90);
  }
  function titlesFrom(data) {
    var list = [];
    if (Array.isArray(data)) list = data;
    else if (data && Array.isArray(data.titles)) list = data.titles;
    else if (data && Array.isArray(data.results)) list = data.results;
    else if (data && Array.isArray(data.items)) list = data.items;
    var out = [];
    var seen = {};
    list.forEach(function (item) {
      var text = plainTitle(item);
      var key = text.toLowerCase();
      if (!text || seen[key]) return;
      seen[key] = true;
      out.push(text);
    });
    return out;
  }
  function cancelTitles() {
    window.clearTimeout(titleTimer);
    titleTimer = 0;
    if (titleAbort) {
      titleAbort.abort();
      titleAbort = null;
    }
  }
  function fetchTitles(q, signal) {
    var opts = { headers: { Accept: "application/json" }, signal: signal };
    var primary = TITLES_URL + "?q=" + encodeURIComponent(q) + "&field=" + FIELD;
    return fetch(primary, opts).then(function (r) {
      if (!r.ok) throw new Error("titles");
      return r.json();
    }).then(function (data) {
      var list = titlesFrom(data);
      if (!list.length) throw new Error("empty");
      return list;
    }).catch(function (err) {
      if (err && err.name === "AbortError") throw err;
      if (signal && signal.aborted) {
        var aborted = new Error("aborted");
        aborted.name = "AbortError";
        throw aborted;
      }
      var catalog = API + "?field=" + FIELD + "&per=20&title=" + encodeURIComponent(q);
      return fetch(catalog, opts).then(function (r) {
        if (!r.ok) throw new Error("catalog");
        return r.json();
      }).then(function (data) { return titlesFrom(data && data.results); });
    });
  }
  function showTitles(q) {
    var needle = String(q || "").trim();
    suggest.textContent = "";
    if (needle.length < 2 || titleInput.value.trim() !== needle) {
      suggest.hidden = true;
      return;
    }
    titleAbort = typeof AbortController !== "undefined" ? new AbortController() : null;
    var signal = titleAbort ? titleAbort.signal : undefined;
    fetchTitles(needle, signal).then(function (hits) {
      if (titleInput.value.trim() !== needle) return;
      var low = needle.toLowerCase();
      hits.sort(function (a, b) {
        var as = a.toLowerCase().indexOf(low) === 0 ? 0 : 1;
        var bs = b.toLowerCase().indexOf(low) === 0 ? 0 : 1;
        return as - bs;   /* keep the list's most-common-first order (alphabetical put misspellings like "Register Nurse" on top) */
      });
      if (!hits.length) { suggest.hidden = true; return; }
      hits.slice(0, 8).forEach(function (title, i) {
        var li = document.createElement("li");
        var btn = document.createElement("button");
        btn.type = "button";
        if (i === 0) btn.className = "is-best";
        var re = new RegExp("(" + escReg(low) + ")", "ig");
        title.split(re).forEach(function (part) {
          if (!part) return;
          if (part.toLowerCase() === low) {
            var strong = document.createElement("strong");
            strong.textContent = part;
            btn.appendChild(strong);
          } else btn.appendChild(document.createTextNode(part));
        });
        btn.addEventListener("click", function () {
          cancelTitles();
          titleInput.value = title;
          setClear();
          hideSuggest();
          go(title);
        });
        li.appendChild(btn);
        suggest.appendChild(li);
      });
      suggest.hidden = false;
    }).catch(function (err) {
      if (err && err.name === "AbortError") return;
      if (titleInput.value.trim() === needle) suggest.hidden = true;
    });
  }
  function scheduleTitles() {
    cancelTitles();
    setClear();
    var needle = titleInput.value.trim();
    if (needle.length < 2) {
      hideSuggest();
      return;
    }
    titleTimer = window.setTimeout(function () { showTitles(needle); }, TITLE_WAIT);
  }
  titleInput.addEventListener("input", scheduleTitles);
  titleInput.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { cancelTitles(); hideSuggest(); }
  });
  document.addEventListener("click", function (e) {
    if (!form.contains(e.target)) hideSuggest();
  });
  form.addEventListener("submit", function () {
    cancelTitles();
    hideSuggest();
  });
})();
