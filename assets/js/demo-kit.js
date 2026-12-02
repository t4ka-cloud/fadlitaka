/*
 * DemoKit — shared shell for every demo page.
 *
 *   DemoKit.init({
 *     slug: "form-pendaftaran",
 *     title: "Registration form + source tracking",
 *     limits: ["No real login", "Emails are logged, not sent"],
 *     printable: false
 *   });
 *   const people = await DemoKit.data("peserta");   // dummy JSON, or the visitor's saved copy
 *   people.push(newPerson);
 *   DemoKit.save("peserta", people);                 // kept in this browser only
 *   DemoKit.toast("Saved");
 *
 * For big files, keep the dummy file untouched and store only the visitor's
 * additions:  const added = DemoKit.local("added", []);
 *
 * Visitor changes live in localStorage under "ft-demo:<slug>:<name>".
 * "Reset demo" wipes only that demo's keys and reloads the original dummy data.
 */
(function () {
  "use strict";

  const ROOT = (function () {
    const src = document.currentScript && document.currentScript.src;
    return src ? src.replace(/assets\/js\/demo-kit\.js(\?.*)?$/, "") : "./";
  })();
  const PREFIX = "ft-demo:";
  const cache = new Map();
  let slug = "demo";

  function key(name) { return PREFIX + slug + ":" + name; }

  function storageGet(name) {
    try {
      const raw = window.localStorage.getItem(key(name));
      return raw === null ? null : JSON.parse(raw);
    } catch (err) {
      return null;
    }
  }

  function storageSet(name, value) {
    try {
      window.localStorage.setItem(key(name), JSON.stringify(value));
      return true;
    } catch (err) {
      return false;
    }
  }

  function storageClear() {
    try {
      const doomed = [];
      for (let i = 0; i < window.localStorage.length; i++) {
        const k = window.localStorage.key(i);
        if (k && k.startsWith(PREFIX + slug + ":")) doomed.push(k);
      }
      doomed.forEach((k) => window.localStorage.removeItem(k));
    } catch (err) {
      /* storage unavailable: nothing to clear */
    }
  }

  async function fetchDummy(name) {
    const res = await fetch(ROOT + "data/dummy/" + name + ".json", { cache: "no-cache" });
    if (!res.ok) throw new Error("Dummy data not found: " + name);
    return res.json();
  }

  async function data(name) {
    if (cache.has(name)) return cache.get(name);
    const saved = storageGet(name);
    const value = saved !== null ? saved : await fetchDummy(name);
    cache.set(name, value);
    return value;
  }

  /* Visitor-only state with no dummy file behind it (e.g. "added" rows). */
  function local(name, fallback) {
    if (cache.has(name)) return cache.get(name);
    const saved = storageGet(name);
    const value = saved !== null ? saved : fallback;
    cache.set(name, value);
    return value;
  }

  function save(name, value) {
    cache.set(name, value);
    if (!storageSet(name, value)) toast("This browser blocks storage, so changes reset on reload");
  }

  function reset() {
    storageClear();
    cache.clear();
    window.location.reload();
  }

  let toastEl = null;
  let toastTimer = 0;
  function toast(message) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "demo-toast";
      toastEl.setAttribute("role", "status");
      toastEl.setAttribute("aria-live", "polite");
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = message;
    toastEl.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("is-on"), 2400);
  }

  function el(tag, attrs, children) {
    const node = document.createElement(tag);
    Object.entries(attrs || {}).forEach(([k, v]) => {
      if (k === "text") node.textContent = v;
      else node.setAttribute(k, v);
    });
    (children || []).forEach((c) => node.appendChild(c));
    return node;
  }

  function buildBar(opts) {
    const back = el("a", { class: "demo-bar__back", href: ROOT + "projects/#demos", text: "← All demos" });
    const tag = el("span", { class: "demo-bar__tag", text: "Demo · dummy data" });
    const title = el("p", { class: "demo-bar__title", text: opts.title || "" });

    const limits = el("details", { class: "demo-limits" }, [
      el("summary", { text: "What this demo leaves out" }),
      el("ul", {}, (opts.limits || []).map((t) => el("li", { text: t })))
    ]);

    const actions = el("div", { class: "demo-bar__actions" });
    if (opts.printable) {
      const print = el("button", { class: "btn btn--sm", type: "button", text: "Print" });
      print.addEventListener("click", () => window.print());
      actions.appendChild(print);
    }
    const resetBtn = el("button", { class: "btn btn--sm", type: "button", text: "Reset demo" });
    let armed = false;
    let armTimer = 0;
    resetBtn.addEventListener("click", () => {
      if (armed) { reset(); return; }
      armed = true;
      resetBtn.textContent = "Click again to reset";
      armTimer = setTimeout(() => { armed = false; resetBtn.textContent = "Reset demo"; }, 3000);
    });
    resetBtn.addEventListener("blur", () => { clearTimeout(armTimer); armed = false; resetBtn.textContent = "Reset demo"; });
    actions.appendChild(resetBtn);

    const inner = el("div", { class: "container demo-bar__inner" }, [back, tag, title, limits, actions]);
    return el("div", { class: "demo-bar", role: "region", "aria-label": "Demo notice" }, [inner]);
  }

  function init(opts) {
    slug = opts.slug || slug;
    document.documentElement.classList.add("js");
    const bar = buildBar(opts);
    document.body.insertBefore(bar, document.body.firstChild);
    const foot = el("footer", { class: "demo-foot" }, [
      el("div", { class: "container", text: "All names, numbers and IDs on this page are fictional. Changes stay in your browser." })
    ]);
    document.body.appendChild(foot);
  }

  const fmt = {
    number: (n) => new Intl.NumberFormat("en-US").format(n),
    rupiah: (n) => "Rp" + new Intl.NumberFormat("id-ID").format(Math.round(n)),
    date: (iso) => new Date(iso + (iso.length === 10 ? "T00:00:00" : "")).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }),
    percent: (n, digits) => (n * 100).toFixed(digits === undefined ? 1 : digits) + "%"
  };

  window.DemoKit = { init, data, local, save, reset, toast, fmt };
})();
