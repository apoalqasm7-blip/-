(function () {
  "use strict";
  var WA = "962795085550";
  var SIZES = window.PF_SIZES, DRINKS = window.PF_DRINKS, TREATS = window.PF_TREATS;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var money = function (n) { return n.toFixed(2); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var PLUS = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>';

  var size = 1; // كبير افتراضياً
  try { var saved = parseInt(localStorage.getItem("pf-size"), 10); if (saved >= 0 && saved < 4) size = saved; } catch (e) {}

  /* ---------- أزرار الحجم (كاسات بأطوال مختلفة) ---------- */
  var cupH = [20, 26, 32, 38];
  $("#sizes").innerHTML = SIZES.map(function (label, i) {
    var h = cupH[i], w = 18 + i * 2, top = 2, bot = h - 1.5;
    var inset = 3 + i * 0.5;
    var cup = "M1 " + top + " L" + (w - 1) + " " + top + " L" + (w - 1 - inset) + " " + bot + " L" + (1 + inset) + " " + bot + " Z";
    var fillTop = top + (h - top) * 0.35;
    var t = (fillTop - top) / (bot - top);
    var fl = 1 + inset * t, fr = w - 1 - inset * t;
    var fill = "M" + fl + " " + fillTop + " L" + fr + " " + fillTop + " L" + (w - 1 - inset) + " " + bot + " L" + (1 + inset) + " " + bot + " Z";
    return '<button type="button" class="size" role="radio" data-i="' + i + '" aria-checked="' + (i === size) + '">' +
      '<svg viewBox="0 0 ' + w + " " + h + '" style="height:' + h + 'px" aria-hidden="true"><path class="fill" d="' + fill + '" fill="none"/><path d="' + cup + '"/></svg>' +
      "<span>" + label + "</span></button>";
  }).join("");

  /* ---------- تابات الأصناف ---------- */
  $("#cats").innerHTML = DRINKS.map(function (g) {
    return '<a class="cat" href="#g-' + g.id + '">' + esc(g.name) + "</a>";
  }).join("");

  /* ---------- مجموعات العصير ---------- */
  $("#groups").innerHTML = DRINKS.map(function (g) {
    var rows = g.items.map(function (it, k) {
      var meta = it[2] || {};
      return '<li class="row" data-g="' + g.id + '" data-k="' + k + '">' +
        '<span class="row__name">' + esc(it[0]) +
        (meta.tag ? '<span class="row__tag">' + esc(meta.tag) + "</span>" : "") +
        (meta.s ? '<span class="season">موسمي</span>' : "") +
        "</span>" +
        '<span class="row__price"></span>' +
        '<button type="button" class="add" aria-label="أضف ' + esc(it[0]) + '">' + PLUS + "</button></li>";
    }).join("");
    return '<section class="group" id="g-' + g.id + '" aria-labelledby="h-' + g.id + '">' +
      '<div class="group__photo"><img src="img/' + g.img + '.webp" alt="عصير ' + esc(g.name) + ' من باشن فروت" loading="lazy" width="900" height="900"></div>' +
      '<div class="group__body"><div class="group__head"><h3 id="h-' + g.id + '">' + esc(g.name) + "</h3>" +
      (g.note ? '<span class="group__note">' + esc(g.note) + "</span>" : "") + "</div>" +
      '<ul class="rows">' + rows + "</ul></div></section>";
  }).join("");

  var byId = {};
  DRINKS.forEach(function (g) { byId[g.id] = g; });

  function paintPrices(animate) {
    document.querySelectorAll(".row").forEach(function (row) {
      var it = byId[row.dataset.g].items[+row.dataset.k];
      var p = it[1][size], el = row.querySelector(".row__price"), btn = row.querySelector(".add");
      if (p == null) {
        el.className = "row__price na"; el.textContent = "مش متوفر";
        btn.disabled = true;
      } else {
        el.className = "row__price"; el.innerHTML = money(p) + "<small>د.أ</small>";
        btn.disabled = false;
        if (animate) { void el.offsetWidth; el.classList.add("price-flip"); }
      }
      btn.setAttribute("aria-label", "أضف " + it[0] + " (" + SIZES[size] + ")");
    });
  }
  paintPrices(false);

  $("#sizes").addEventListener("click", function (e) {
    var b = e.target.closest(".size"); if (!b) return;
    size = +b.dataset.i;
    try { localStorage.setItem("pf-size", size); } catch (e2) {}
    document.querySelectorAll(".size").forEach(function (x) { x.setAttribute("aria-checked", String(x === b)); });
    paintPrices(true);
  });
  // تنقل بالأسهم بين الأحجام
  $("#sizes").addEventListener("keydown", function (e) {
    if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
    var d = e.key === "ArrowLeft" ? 1 : -1; // RTL
    var n = Math.max(0, Math.min(3, size + d));
    var b = document.querySelector('.size[data-i="' + n + '"]'); b.focus(); b.click();
  });

  /* ---------- الحلويات ---------- */
  $("#treats-grid").innerHTML = TREATS.map(function (t) {
    var opts = t.opts.map(function (o, i) {
      return '<button type="button" class="opt-btn" role="radio" data-i="' + i + '" aria-checked="' + (i === 0) + '">' +
        esc(o[0]) + "<b>" + money(o[1]) + "</b></button>";
    }).join("");
    return '<article class="treat' + (t.big ? " treat--big" : "") + '" data-t="' + t.id + '">' +
      '<div class="treat__img"><img src="img/' + t.img + '.webp" alt="' + esc(t.name) + '" loading="lazy" width="900" height="675"></div>' +
      '<div class="treat__body"><h3>' + esc(t.name) + "</h3>" +
      (t.desc ? '<p class="treat__desc">' + esc(t.desc) + "</p>" : "") +
      (t.opts.length > 1 ? '<div class="opts" role="radiogroup" aria-label="اختار ' + esc(t.name) + '">' + opts + "</div>" :
        '<p class="treat__desc">' + money(t.opts[0][1]) + " د.أ</p>") +
      '<button type="button" class="btn btn--primary treat__add">أضف للطلب</button></div></article>';
  }).join("");

  var treatById = {};
  TREATS.forEach(function (t) { treatById[t.id] = t; });

  $("#treats-grid").addEventListener("click", function (e) {
    var card = e.target.closest(".treat"); if (!card) return;
    var opt = e.target.closest(".opt-btn");
    if (opt) {
      card.querySelectorAll(".opt-btn").forEach(function (x) { x.setAttribute("aria-checked", String(x === opt)); });
      return;
    }
    if (e.target.closest(".treat__add")) {
      var t = treatById[card.dataset.t];
      var sel = card.querySelector('.opt-btn[aria-checked="true"]');
      var o = t.opts[sel ? +sel.dataset.i : 0];
      addToCart(t.name, o[0], o[1]);
    }
  });

  /* ---------- السلة ---------- */
  var cart = [];
  try { cart = JSON.parse(localStorage.getItem("pf-cart")) || []; } catch (e) { cart = []; }

  function addToCart(name, opt, price) {
    var key = name + "|" + opt;
    var line = cart.find(function (l) { return l.key === key; });
    if (line) line.q++; else cart.push({ key: key, name: name, opt: opt, price: price, q: 1 });
    save(); toast("انضاف: " + name + " (" + opt + ")");
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest(".add"); if (!b || b.disabled) return;
    var row = b.closest(".row"), it = byId[row.dataset.g].items[+row.dataset.k];
    addToCart(it[0], SIZES[size], it[1][size]);
    b.classList.add("done"); setTimeout(function () { b.classList.remove("done"); }, 500);
  });

  function totals() {
    return cart.reduce(function (a, l) { a.n += l.q; a.sum += l.q * l.price; return a; }, { n: 0, sum: 0 });
  }

  function save() {
    try { localStorage.setItem("pf-cart", JSON.stringify(cart)); } catch (e) {}
    render();
  }

  function render() {
    var t = totals();
    $("#cartbar").hidden = t.n === 0;
    document.body.classList.toggle("has-cart", t.n > 0);
    $("#cart-count").textContent = t.n;
    $("#cart-total").textContent = money(t.sum) + " د.أ";
    $("#sheet-total").textContent = money(t.sum) + " د.أ";
    $("#sheet-list").innerHTML = cart.map(function (l, i) {
      return '<li class="line"><div><div class="line__name">' + esc(l.name) + '</div><div class="line__meta">' + esc(l.opt) + "، " + money(l.price) + " د.أ للواحد</div></div>" +
        '<div class="line__price">' + money(l.price * l.q) + "</div>" +
        '<div class="qty"><button type="button" data-q="' + i + '" data-d="1" aria-label="زيد واحد">+</button>' +
        "<output>" + l.q + "</output>" +
        '<button type="button" data-q="' + i + '" data-d="-1" aria-label="نقّص واحد">−</button></div></li>';
    }).join("") || '<li class="line"><div class="line__meta">السلة فاضية.</div></li>';
    $("#send").href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(message());
    if (t.n === 0 && !$("#sheet").hidden) closeSheet();
  }

  function message() {
    var t = totals();
    var lines = cart.map(function (l) { return "- " + l.q + " × " + l.name + " (" + l.opt + ") = " + money(l.q * l.price) + " د.أ"; });
    var name = ($("#o-name") || {}).value, note = ($("#o-note") || {}).value;
    return ["مرحبا باشن فروت، بدي أطلب:"].concat(lines, ["", "المجموع: " + money(t.sum) + " د.أ"],
      name ? ["الاسم: " + name] : [], note ? ["ملاحظات: " + note] : []).join("\n");
  }

  $("#sheet-list").addEventListener("click", function (e) {
    var b = e.target.closest("[data-q]"); if (!b) return;
    var l = cart[+b.dataset.q]; l.q += +b.dataset.d;
    if (l.q <= 0) cart.splice(+b.dataset.q, 1);
    save();
  });
  ["#o-name", "#o-note"].forEach(function (s) { $(s).addEventListener("input", render); });

  var lastFocus;
  function openSheet() { lastFocus = document.activeElement; $("#sheet").hidden = false; document.body.style.overflow = "hidden"; $(".sheet .iconbtn").focus(); }
  function closeSheet() { $("#sheet").hidden = true; document.body.style.overflow = ""; if (lastFocus) lastFocus.focus(); }
  $("#cartbar").addEventListener("click", openSheet);
  $("#sheet").addEventListener("click", function (e) { if (e.target.closest("[data-close]")) closeSheet(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !$("#sheet").hidden) closeSheet(); });

  var tt;
  function toast(msg) {
    var el = $("#toast"); el.textContent = msg; el.classList.add("show");
    clearTimeout(tt); tt = setTimeout(function () { el.classList.remove("show"); }, 1600);
  }

  render();

  /* ---------- تمييز التاب الحالي وقت التمرير ---------- */
  var catLinks = {};
  document.querySelectorAll(".cat").forEach(function (a) { catLinks[a.getAttribute("href").slice(3)] = a; });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = en.target.id.slice(2);
        Object.keys(catLinks).forEach(function (k) { catLinks[k].setAttribute("aria-current", String(k === id)); });
        var a = catLinks[id], bar = $("#cats");
        if (a) bar.scrollTo({ left: a.offsetLeft - bar.clientWidth / 2 + a.clientWidth / 2, behavior: "smooth" });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll(".group").forEach(function (g) { io.observe(g); });
  }

  /* ---------- حماية المحتوى ---------- */
  var editable = function (el) { return el && el.closest && el.closest("input, textarea"); };
  ["contextmenu", "copy", "cut", "dragstart", "selectstart"].forEach(function (ev) {
    document.addEventListener(ev, function (e) { if (!editable(e.target)) e.preventDefault(); });
  });
  document.querySelectorAll("img").forEach(function (img) { img.setAttribute("draggable", "false"); });
})();
