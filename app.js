var _a;
for (const T of [Array.prototype, String.prototype]) T.at || (T.at = function(i) {
  return this[i < 0 ? this.length + i : i];
});
(_a = Array.prototype).findLastIndex || (_a.findLastIndex = function(f) {
  for (let i = this.length - 1; i >= 0; i--) if (f(this[i], i)) return i;
  return -1;
});
const file = (p) => {
  var _a2;
  return ((_a2 = self.HOWW) == null ? void 0 : _a2.url(p)) || p;
};
const $ = (id) => document.getElementById(id), make = (tag, text) => {
  const e = document.createElement(tag);
  if (text) e.textContent = text;
  return e;
};
const store = { get: () => {
  try {
    return JSON.parse(localStorage.getItem("howw-seen") || "[]");
  } catch {
    return [];
  }
}, add: (s) => {
  try {
    localStorage.setItem("howw-seen", JSON.stringify([.../* @__PURE__ */ new Set([...store.get(), s])]));
  } catch {
  }
} };
let topics, cur, viewer, loading = 0, homeY = 0;
const V = self.makeFilm ? self.makeFilm() : $("v"), stage = document.querySelector(".stage"), cards = [...document.querySelectorAll(".card")], parts = [...document.querySelectorAll(".part")];
function marks() {
  const s = store.get(), n = cards.filter((c) => {
    const on = s.includes(c.hash.slice(1));
    c.classList.toggle("seen", on);
    return on;
  }).length;
  $("prog").hidden = !n;
  $("prog").textContent = n === cards.length ? `You have watched all ${n}. Nice work.` : `You have watched ${n} of ${cards.length}.`;
  const next = cards.find((c) => !s.includes(c.hash.slice(1)));
  if (n && next) {
    $("start").href = next.hash;
    $("start").textContent = `Next up: ${next.querySelector("b").textContent}`;
  }
}
$("find").addEventListener("input", (e) => {
  const w = e.target.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  cards.forEach((c) => c.hidden = !w.every((x) => c.dataset.find.includes(x)));
  parts.forEach((p) => p.hidden = !p.querySelector(".card:not([hidden])"));
  $("none").hidden = parts.some((p) => !p.hidden);
});
const nav = [...document.querySelectorAll("[data-go]")];
nav.forEach((b) => b.addEventListener("click", () => {
  $("find").value = "";
  $("find").dispatchEvent(new Event("input"));
  $(b.dataset.go + "-part").scrollIntoView({ behavior: "smooth" });
}));
const seenPart = new IntersectionObserver((es) => es.forEach((e) => {
  if (!e.isIntersecting) return;
  nav.forEach((b) => {
    const on = b.dataset.go + "-part" === e.target.id;
    on ? b.setAttribute("aria-current", "true") : b.removeAttribute("aria-current");
    if (on) b.parentElement.scrollTo({ left: b.offsetLeft - b.parentElement.offsetLeft - 40, behavior: "smooth" });
  });
}), { rootMargin: "-30% 0px -60% 0px" });
parts.forEach((p) => seenPart.observe(p));
const mode = (m) => {
  stage.dataset.mode = m;
  $("tab-v").setAttribute("aria-selected", m === "v");
  $("tab-m").setAttribute("aria-selected", m === "m");
};
$("tab-v").onclick = () => mode("v");
$("tab-m").onclick = () => {
  mode("m");
  if (!(viewer == null ? void 0 : viewer.S)) load3d();
};
$("m-load").onclick = load3d;
function leave() {
  V.pause();
  if (V.close) V.close();
  else {
    V.removeAttribute("src");
    V.load();
  }
  viewer == null ? void 0 : viewer.clear();
  loading++;
  $("mod").classList.remove("on");
  $("ctl").hidden = $("tip").hidden = true;
  $("m-msg").textContent = $("cap").textContent = "";
  $("m-load").hidden = false;
}
async function open(slug) {
  topics || (topics = self.HOWW ? JSON.parse(self.HOWW.text("topics.json")) : await fetch("topics.json").then((r) => r.json()));
  const i = topics.findIndex((t2) => t2.slug === slug);
  if (i < 0) return home();
  if (!$("home").hidden) homeY = scrollY;
  leave();
  const t = cur = topics[i];
  $("home").hidden = true;
  $("topic").hidden = false;
  scrollTo(0, 0);
  document.title = `${t.name} · How our world works`;
  $("where").textContent = t.tag ? `${t.ch} · ${t.tag}` : t.ch;
  $("t-title").textContent = t.title;
  $("t-q").textContent = t.q;
  $("t-idea").textContent = t.idea;
  if (!V.open) V.poster = file(`poster/${slug}.jpg`);
  $("m-pic").src = file(`img/${slug}.jpg`);
  $("v-play").hidden = false;
  if (V.open) V.open(slug);
  else V.src = file(`video/${slug}.mp4`);
  $("m-pic").alt = `${t.name}, cut open`;
  mode("v");
  $("steps").replaceChildren(...t.steps.map(([a, , tx]) => {
    const li = make("li"), b = make("button", tx);
    b.onclick = () => {
      seek(a + 0.05);
      V.play().catch(() => {
      });
      stage.scrollIntoView({ behavior: "smooth", block: "center" });
    };
    li.append(b);
    return li;
  }));
  $("t-notes").replaceChildren(...t.notes.map((n) => make("li", n)));
  $("t-refs").replaceChildren(...t.refs.map(([n, u]) => {
    const li = make("li"), a = make("a", n);
    a.href = u;
    a.target = "_blank";
    a.rel = "noopener";
    li.append(a);
    return li;
  }));
  [["prev", topics[i - 1], "Before this"], ["next", topics[i + 1], "Next lesson"]].forEach(([id, o, lab]) => {
    const a = $(id);
    a.hidden = !o;
    if (!o) return;
    a.href = "#" + o.slug;
    const im = make("img");
    im.src = file(`img/${o.slug}.jpg`);
    im.alt = "";
    const sp = make("span");
    sp.append(make("small", lab), o.name);
    a.replaceChildren(...id === "prev" ? [im, sp] : [sp, im]);
  });
}
function home() {
  if ($("home").hidden) {
    leave();
    $("topic").hidden = true;
    $("home").hidden = false;
    document.title = "How our world works";
    marks();
    scrollTo(0, homeY);
  }
}
V.addEventListener("error", async () => {
  if (V.open || !cur || !V.getAttribute("src") || V.src.startsWith("blob:")) return;
  const s = cur.slug, r = await fetch(`video/${s}.mp4`).catch(() => null);
  if ((r == null ? void 0 : r.ok) && cur.slug === s) {
    V.src = URL.createObjectURL(new Blob([await r.arrayBuffer()], { type: "video/mp4" }));
    V.play().catch(() => {
    });
  }
});
const seek = (t) => {
  want = t;
  if (V.readyState) V.currentTime = t;
  else {
    V.addEventListener("loadedmetadata", () => V.currentTime = t, { once: true });
    V.preload = "auto";
    V.load();
  }
};
let want = null, last = [0, 0];
V.addEventListener("seeked", () => want = null);
function now() {
  if (want !== null) return want;
  const v = V.currentTime, p = performance.now();
  if (V.paused || V.seeking) {
    last = [v, p];
    return v;
  }
  if (v !== last[0]) last = [v, p];
  return Math.min(v + Math.min(0.25, (p - last[1]) / 1e3 * (V.currentTime === last[0] ? 1 : 0)), cur.total);
}
async function load3d() {
  if (loading3d || !cur) return;
  loading3d = true;
  const id = loading, slug = cur.slug;
  $("m-load").hidden = true;
  $("m-msg").textContent = "Loading the model…";
  try {
    if (!viewer) {
      const { Viewer } = await import("./viewer.js");
      viewer = new Viewer($("c"));
      viewer.onTouch = () => $("tip").hidden = true;
    }
    viewer.clear();
    viewer.clock = now;
    viewer.t = now();
    await viewer.load(slug, cur.bytes, (p) => {
      if (id === loading) $("m-msg").textContent = `Loading the model… ${Math.round(p * 100)}%`;
    });
    if (id !== loading) {
      viewer.clear();
      return;
    }
    $("mod").classList.add("on");
    $("ctl").hidden = $("tip").hidden = false;
    $("m-msg").textContent = "";
    $("home-view").onclick = () => viewer.reset();
    if (V.currentTime < 0.1 && V.paused) V.play().catch(() => {
    });
  } catch (e) {
    console.error(e);
    if (id === loading) {
      $("m-msg").textContent = /WebGL/.test(e.message) ? "Turning models in 3D needs iOS 15 or newer. The video still works." : "The 3D view could not load on this device. The video still works.";
      $("m-load").hidden = false;
    }
  } finally {
    loading3d = false;
  }
}
let loading3d = false;
if (V.open) {
  $("vp").onclick = $("v").onclick = () => {
    if (V.ended) V.currentTime = 0;
    V.paused ? V.play() : V.pause();
  };
  $("vs").addEventListener("input", (e) => V.currentTime = e.target.value / 1e3 * cur.total);
  V.addEventListener("timeupdate", () => {
    if (document.activeElement !== $("vs") || !V.paused) $("vs").value = V.currentTime / cur.total * 1e3;
  });
  ["play", "pause", "ended"].forEach((k) => V.addEventListener(k, () => {
    $("vp").classList.toggle("is", !V.paused);
    $("vp").setAttribute("aria-label", V.paused ? "Play" : "Pause");
  }));
}
$("v-play").onclick = () => V.play().catch(() => {
});
V.addEventListener("play", () => $("v-play").hidden = true);
$("play").onclick = () => {
  if (V.ended) V.currentTime = 0;
  V.paused ? V.play().catch(() => {
  }) : V.pause();
};
const ui = () => {
  $("play").classList.toggle("is", !V.paused);
  $("play").setAttribute("aria-label", V.paused ? "Play" : "Pause");
};
["play", "pause", "ended"].forEach((k) => V.addEventListener(k, ui));
V.addEventListener("ended", () => {
  store.add(cur.slug);
});
let drag = false;
$("seek").addEventListener("input", (e) => {
  drag = true;
  seek(e.target.value / 1e3 * cur.total);
});
$("seek").addEventListener("change", () => drag = false);
V.addEventListener("timeupdate", () => {
  if (!cur) return;
  const t = V.currentTime;
  if (!drag) $("seek").value = t / cur.total * 1e3;
  const k = cur.steps.findLastIndex((s) => t >= s[0] - 0.05);
  [...$("steps").querySelectorAll("button")].forEach((b, i) => i === k ? b.setAttribute("aria-current", "step") : b.removeAttribute("aria-current"));
  $("cap").textContent = say(t);
  if (t > cur.total * 0.8) store.add(cur.slug);
});
function say(t) {
  const s = cur.steps.find((s2) => t >= s2[0] && t < s2[1] + 0.35);
  if (!s) return "";
  const P = s[2].match(/[^.?!]+[.?!]+/g) || [s[2]], N = P.reduce((a2, p) => a2 + p.length, 0);
  let a = s[0];
  for (const p of P) {
    a += (s[1] - s[0]) * p.length / N;
    if (t < a) return p.trim();
  }
  return P.at(-1).trim();
}
const route = () => {
  const h = location.hash.slice(1);
  h ? open(h).catch(console.error) : home();
};
$("back").addEventListener("click", (e) => {
  e.preventDefault();
  location.hash = "";
  home();
});
addEventListener("hashchange", route);
addEventListener("keydown", (e) => {
  if (e.key === "Escape" && !$("topic").hidden) {
    location.hash = "";
    home();
  }
});
marks();
route();
