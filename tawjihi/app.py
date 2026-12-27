# -*- coding: utf-8 -*-
"""
توجيهي إنجليزي — English Tawjihi
موقع خفيف (Flask + SQLite) بملف واحد:
- واجهة: شاشة لودينق تتحرك على اللوجو عند كل تنقّل، كاروسيل (دوّار)، شريط متحرك (تيكر)،
  إعلانات/تعليمات متعددة تظهر عند الدخول، أقسام ومنتجات.
- لوحة أدمن محمية بكلمة سر لإدارة كل ذلك.
شغّله على Termux:  python app.py   ثم مرّره عبر Cloudflare tunnel.
"""
import os, threading, sqlite3, json, time, secrets, functools, re, subprocess, hashlib, random
import urllib.request, urllib.error, urllib.parse, base64, glob, tempfile
from html import escape as html_escape
from flask import (Flask, request, session, redirect, jsonify,
                   Response, g, abort, send_from_directory)

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(APP_DIR, "data.db")
UPLOADS = os.path.join(APP_DIR, "uploads")
ASSETS = os.path.join(APP_DIR, "assets")
CACHE = os.path.join(APP_DIR, "cache")
VERSION = "4.9.1"

app = Flask(__name__)
def _load_secret():
    if os.environ.get("SECRET_KEY"):
        return os.environ["SECRET_KEY"]
    p = os.path.join(APP_DIR, ".secret_key")
    try:
        k = open(p).read().strip()
        if k:
            return k
    except Exception:
        pass
    k = secrets.token_hex(32)
    try:
        with open(p, "w") as f:
            f.write(k)
    except Exception:
        pass
    return k
app.secret_key = _load_secret()
app.config["PERMANENT_SESSION_LIFETIME"] = 60 * 60 * 24 * 365

# ---------------------------------------------------------------- DB
def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA journal_mode=WAL")
    return g.db

@app.teardown_appcontext
def _close(_e):
    d = g.pop("db", None)
    if d: d.close()

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings(k TEXT PRIMARY KEY, v TEXT);
CREATE TABLE IF NOT EXISTS announcements(
  id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, body TEXT,
  active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS slides(
  id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, subtitle TEXT,
  image TEXT, link TEXT, active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS categories(
  id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, emoji TEXT,
  image TEXT, active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS groups(
  id INTEGER PRIMARY KEY AUTOINCREMENT, cat_id INTEGER, name TEXT,
  image TEXT, active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS supports(
  id INTEGER PRIMARY KEY AUTOINCREMENT, label TEXT, value TEXT,
  active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS products(
  id INTEGER PRIMARY KEY AUTOINCREMENT, cat_id INTEGER, group_id INTEGER, name TEXT,
  descr TEXT, price TEXT, image TEXT, file TEXT, wa INTEGER DEFAULT 0,
  pages INTEGER DEFAULT 0, size INTEGER DEFAULT 0, downloads INTEGER DEFAULT 0,
  rating_sum INTEGER DEFAULT 0, rating_count INTEGER DEFAULT 0,
  active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS exams(
  id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, subject TEXT, descr TEXT,
  time_limit INTEGER DEFAULT 0, pass_mark INTEGER DEFAULT 50, shuffle INTEGER DEFAULT 1,
  image TEXT, active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS books(
  id INTEGER PRIMARY KEY AUTOINCREMENT, subject TEXT, title TEXT, file TEXT,
  active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS seats(
  id INTEGER PRIMARY KEY AUTOINCREMENT, file TEXT, label TEXT, token TEXT UNIQUE,
  sub TEXT, email TEXT, name TEXT, created INTEGER DEFAULT 0, claimed_at INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS students(
  sub TEXT PRIMARY KEY, email TEXT DEFAULT '', name TEXT DEFAULT '', picture TEXT DEFAULT '',
  created INTEGER DEFAULT 0, last_seen INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS file_share(
  file TEXT PRIMARY KEY, goal INTEGER DEFAULT 0, code TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS seat_users(
  seat_id INTEGER, sub TEXT, name TEXT DEFAULT '', email TEXT DEFAULT '', created INTEGER DEFAULT 0,
  PRIMARY KEY(seat_id, sub));
CREATE TABLE IF NOT EXISTS nebras_attempts(
  id INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT, done INTEGER DEFAULT 0, created INTEGER);
CREATE TABLE IF NOT EXISTS questions(
  id INTEGER PRIMARY KEY AUTOINCREMENT, exam_id INTEGER, text TEXT,
  opts TEXT, correct INTEGER DEFAULT 0, explain TEXT, sort INTEGER DEFAULT 0);
"""

WELCOME_DEFAULT = "أهلاً فيك بمنصة توجيهي — كل المواد والملفات اللي بتحتاجها بمكان واحد، وحمّل اللي بدك إياه مباشرة."

DEFAULT_SETTINGS = {
    "store_name": "Tawjihi",
    "tagline": "توجيهي — منصّتك للتفوّق",
    "logo_url": "/assets/logo.jpg",
    "nebras_img": "/assets/fatan.png",
    "join_wa": "", "join_wa_text": "", "join_wa_sub": "", "join_tg": "", "join_tg_text": "", "join_tg_sub": "",
    "join_style": "ticket", "join_color": "app",
    "google_client_id": "", "google_client_secret": "", "site_url": "",
    "whatsapp": "962790000000",
    "brand": "#2563EB",
    "brand2": "#4F8BFF",
    "navy": "#0E2A6B",
    "ticker_text": "أهلاً فيكم بمنصة توجيهي · مواد وملفات لكل الوحدات · حمّل الملف اللي بدك إياه مباشرة",
    "admin_pass": "admin123",
    "intro_enabled": "1",
    "welcome_msg": WELCOME_DEFAULT,
    "admin_theme": "dark",
    "exam_date": "",
    "exam_label": "امتحان التوجيهي",
    "sound_mode": "off",     # off | music | speech
    "sound_url": "",         # ملف موسيقى خلفية (لوضع music)
    "bg_type": "navy",       # navy(افتراضي) | solid | gradient | pattern
    "bg1": "#0a1020",        # لون الخلفية الأساسي
    "bg2": "#1a0f2e",        # اللون الثاني (للتدرّج)
    "bg_pattern": "dots",    # dots | grid (لوضع pattern)
    "ai_key": "",            # مفتاح Gemini API قديم (يبقى بالسيرفر فقط)
    "ai_keys": "",           # عدة مفاتيح Gemini (مفتاح بكل سطر) — بيتناوبوا تلقائياً للسرعة
    "ai_model": "gemini-2.0-flash",
}

def seed():
    d = db()
    cur = {r["k"] for r in d.execute("SELECT k FROM settings")}
    for k, v in DEFAULT_SETTINGS.items():
        if k not in cur:
            d.execute("INSERT INTO settings(k,v) VALUES(?,?)", (k, v))
    # ترحيل v4.0.0: شعار المساعد القديم (نبراس) → شعار فطن الجديد، إلا إذا الأدمن حاطط صورة خاصة
    _ni = d.execute("SELECT v FROM settings WHERE k='nebras_img'").fetchone()
    if (not _ni) or (_ni["v"] in ("", "/assets/nebras.jpg")):
        d.execute("INSERT INTO settings(k,v) VALUES('nebras_img','/assets/fatan.png') ON CONFLICT(k) DO UPDATE SET v=excluded.v")
    if not d.execute("SELECT 1 FROM announcements LIMIT 1").fetchone():
        anns = [
            ("أهلاً وسهلاً", "منوّرين منصة توجيهي! تصفّح الأقسام تحت وحمّل الملف اللي بدك إياه."),
            ("كيف تحمّل؟", "ادخل على القسم، اختَر الملف، واضغط «تحميل» وبينزل مباشرة على جهازك."),
            ("تحديث مستمر", "منضيف ملفات ومواد جديدة باستمرار — تابعنا."),
        ]
        for i,(t,b) in enumerate(anns):
            d.execute("INSERT INTO announcements(title,body,sort) VALUES(?,?,?)", (t,b,i))
    if not d.execute("SELECT 1 FROM slides LIMIT 1").fetchone():
        sl = [
            ("ابدأ من الأساس", "قواعد وشرح مبسّط لكل الوحدات", ""),
            ("نماذج امتحانات", "أسئلة سنوات سابقة مع الحلول", ""),
            ("جاهز للتوجيهي؟", "ملفات ومراجعات تمشيك خطوة بخطوة", ""),
        ]
        for i,(t,s,img) in enumerate(sl):
            d.execute("INSERT INTO slides(title,subtitle,image,sort) VALUES(?,?,?,?)", (t,s,img,i))
    if not d.execute("SELECT 1 FROM categories LIMIT 1").fetchone():
        cats = ["القواعد","المفردات","الكتابة","الرواية","نماذج امتحانات","ملخصات"]
        cid=[]
        for i,n in enumerate(cats):
            c=d.execute("INSERT INTO categories(name,emoji,sort) VALUES(?,?,?)", (n,"",i)); cid.append(c.lastrowid)
        # مجموعات داخل الأقسام
        groups=[(cid[0],"الوحدة الأولى"),(cid[0],"الوحدة الثانية"),
                (cid[4],"دورة 2023"),(cid[4],"دورة 2024")]
        gid=[]
        for i,(cc,gn) in enumerate(groups):
            g=d.execute("INSERT INTO groups(cat_id,name,sort) VALUES(?,?,?)",(cc,gn,i)); gid.append(g.lastrowid)
        demo=[
            (cid[0],gid[0],"شرح قواعد الوحدة الأولى","ملف شامل بالأمثلة","مجاني"),
            (cid[0],gid[1],"شرح قواعد الوحدة الثانية","تمارين محلولة","مجاني"),
            (cid[4],gid[3],"نماذج 2024 محلولة","أسئلة كاملة مع الإجابات","مجاني"),
            (cid[1],None,"بنك الكلمات","كل مفردات المنهاج مترجمة","مجاني"),
        ]
        for i,(cc,gg,n,ds,pr) in enumerate(demo):
            d.execute("INSERT INTO products(cat_id,group_id,name,descr,price,sort) VALUES(?,?,?,?,?,?)",(cc,gg,n,ds,pr,i))
    d.commit()

def migrate():
    d = db()
    cols = {r["name"] for r in d.execute("PRAGMA table_info(products)")}
    for col, ddl in [("file", "TEXT"), ("group_id", "INTEGER"),
                     ("pages", "INTEGER DEFAULT 0"), ("size", "INTEGER DEFAULT 0"),
                     ("downloads", "INTEGER DEFAULT 0"),
                     ("rating_sum", "INTEGER DEFAULT 0"), ("rating_count", "INTEGER DEFAULT 0")]:
        if col not in cols:
            d.execute("ALTER TABLE products ADD COLUMN %s %s" % (col, ddl))
    scols = {r["name"] for r in d.execute("PRAGMA table_info(seats)")}
    if scols and "granted" not in scols:
        d.execute("ALTER TABLE seats ADD COLUMN granted INTEGER DEFAULT 0")
    sk = {r["k"] for r in d.execute("SELECT k FROM settings")}
    defs = {"navy": "#0E2A6B", "welcome_msg": WELCOME_DEFAULT, "admin_theme": "dark",
            "exam_date": "", "exam_label": "امتحان التوجيهي",
            "sound_mode": "off", "sound_url": "",
            "bg_type": "navy", "bg1": "#0a1020", "bg2": "#1a0f2e", "bg_pattern": "dots",
            "ai_key": "", "ai_keys": "", "ai_model": "gemini-2.0-flash"}
    for k, v in defs.items():
        if k not in sk:
            d.execute("INSERT INTO settings(k,v) VALUES(?,?)", (k, v))
    d.commit()

def _pdf_pages(path):
    try:
        out = subprocess.run(["pdfinfo", path], capture_output=True, text=True, timeout=20).stdout
        for line in out.splitlines():
            if line.startswith("Pages:"):
                return int(line.split(":", 1)[1].strip())
    except Exception:
        pass
    return 0

with app.app_context():
    db().executescript(SCHEMA); migrate(); seed()

# ---------------------------------------------------------------- helpers
def settings():
    return {r["k"]: r["v"] for r in db().execute("SELECT k,v FROM settings")}

def pub_data():
    d = db()
    s = settings()
    for _k in ("admin_pass", "ai_key", "ai_keys", "google_client_secret"):   # أسرار: ما بتطلع للزوار أبداً
        s.pop(_k, None)
    def rows(q): return [dict(r) for r in d.execute(q)]
    return {
        "settings": s,
        "announcements": rows("SELECT * FROM announcements WHERE active=1 ORDER BY sort,id"),
        "slides": rows("SELECT * FROM slides WHERE active=1 ORDER BY sort,id"),
        "categories": rows("SELECT * FROM categories WHERE active=1 ORDER BY sort,id"),
        "groups": rows("SELECT * FROM groups WHERE active=1 ORDER BY sort,id"),
        "products": rows("SELECT * FROM products WHERE active=1 ORDER BY sort,id"),
        "supports": rows("SELECT * FROM supports WHERE active=1 ORDER BY sort,id"),
        "exams": rows("SELECT e.*, (SELECT COUNT(*) FROM questions q WHERE q.exam_id=e.id) AS qcount "
                      "FROM exams e WHERE e.active=1 AND (SELECT COUNT(*) FROM questions q WHERE q.exam_id=e.id)>0 "
                      "ORDER BY e.sort,e.id"),
        "dev": dev_credit(s),
        "version": VERSION,
    }

def dev_credit(s):
    # توقيع المطوّر «أورنتس» — نفس اللي بأورنتس (يتغيّر من .env إن حبيت)
    try:
        sc = json.loads(s.get("dev_showcase") or "[]")
        if not isinstance(sc, list): sc = []
    except Exception:
        sc = []
    return {
        "on": os.getenv("DEV_CREDIT", "1") != "0",
        "name": os.getenv("DEV_NAME", "ORNETES"),
        "name_ar": os.getenv("DEV_NAME_AR", "أورنتس"),
        "tagline": os.getenv("DEV_TAGLINE", "برمج بإتقان بواسطة"),
        "whatsapp": re.sub(r"\D", "", os.getenv("DEV_WHATSAPP", "963931159284")),
        "telegram": os.getenv("DEV_TELEGRAM", "").strip().lstrip("@"),
        "logo": (s.get("dev_logo") or os.getenv("DEV_LOGO", "/assets/dev-ornetes.png")).strip(),
        "showcase": [x for x in sc if x],
    }

def need_admin(f):
    @functools.wraps(f)
    def w(*a, **k):
        if not session.get("admin"):
            return jsonify({"error": "unauthorized"}), 401
        return f(*a, **k)
    return w

# ---------------------------------------------------------------- public
def _no_store(resp):
    resp.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp

def _login_student(sub, email, name, picture=""):
    now = int(time.time())
    d = db()
    d.execute("""INSERT INTO students(sub,email,name,picture,created,last_seen) VALUES(?,?,?,?,?,?)
                 ON CONFLICT(sub) DO UPDATE SET email=excluded.email, name=excluded.name,
                 picture=excluded.picture, last_seen=excluded.last_seen""",
              (sub, email or "", name or "", picture or "", now, now))
    d.commit()
    session["gu"] = {"sub": sub, "email": email or "", "name": name or "", "picture": picture or ""}
    session.permanent = True

def _js(v):
    return json.dumps(v, ensure_ascii=False).replace("</", "<\\/")

GATE_CSS = r"""
#tjGate{position:fixed;inset:0;z-index:99999;display:flex;align-items:flex-end;justify-content:center;
 background:rgba(6,9,16,.68);
 font-family:system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif;direction:rtl}
#tjGate.off{display:none}
#tjGate .sh{position:relative;width:100%;max-width:520px;box-sizing:border-box;background:#161b27;color:#f1f5f9;
 border-radius:34px 34px 0 0;padding:82px 22px 28px;text-align:center;box-shadow:0 -12px 40px rgba(0,0,0,.45);
 animation:tjUp .35s ease-out}
@keyframes tjUp{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}
#tjGate .lg{position:absolute;top:-62px;left:50%;transform:translateX(-50%);width:124px;height:124px;border-radius:50%;
 background:#262a33;border:7px solid #1e2433;display:grid;place-items:center;overflow:hidden;
 font-size:46px;font-weight:800;color:#d4b483;box-sizing:border-box}
#tjGate .lg img{width:100%;height:100%;object-fit:cover}
#tjGate h2{margin:0 0 10px;font-size:26px;font-weight:800;line-height:1.4}
#tjGate .sub{margin:0 auto 22px;color:#94a3b8;font-size:16px;line-height:1.8;max-width:360px}
#tjGate .gb{display:flex;justify-content:center;min-height:46px;margin-bottom:14px;background:#fff;border-radius:999px;overflow:hidden}
#tjGate .br{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;padding:15px;border-radius:999px;
 border:1.5px solid #334155;background:transparent;color:#f1f5f9;font-size:17px;font-weight:800;cursor:pointer;font-family:inherit}
#tjGate .br svg{width:22px;height:22px;stroke:#d4b483}
#tjGate .hp{display:inline-flex;gap:8px;align-items:center;margin-top:18px;color:#94a3b8;text-decoration:none;font-size:15px}
#tjGate .hp svg{width:20px;height:20px;stroke:#94a3b8}
#tjGate .er{color:#f87171;min-height:1em;margin:8px 0 0;font-size:14px}
"""

def _gate_snippet(next_url="/", browse=True, sub_text=None):
    s = settings()
    cid = (s.get("google_client_id") or "").strip()
    name = (s.get("store_name") or "توجيهي").strip()
    logo = (s.get("logo_url") or "").strip()
    wa = re.sub(r"\D", "", s.get("whatsapp") or "")
    lg = ('<img src="' + html_escape(logo) + '" alt="">') if logo else html_escape(name[:1] or "ت")
    sub_text = sub_text or "ادخل بحساب جوجل بضغطة وحدة، وبتشوف الملفات وبتحمّلها."
    btn = '<div class="gb" id="tjGb"></div>' if cid else '<p class="er">الأدمن لازم يحط Google Client ID من لوحة الإدارة ← الإعدادات.</p>'
    bag = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8h12l-1 12H7z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>'
    chat = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v11H8l-4 4z"/><path d="M9 10h.01M12 10h.01M15 10h.01"/></svg>'
    browse_btn = ('<button class="br" type="button" onclick="tjBrowse()">' + bag + 'تفرّج على المنصة أول</button>') if browse else ''
    help_link = ('<a class="hp" href="https://wa.me/' + wa + '" target="_blank" rel="noopener">' + chat + 'مشكلة بالدخول؟ احكي الدعم</a>') if wa else ''
    return ('<style>' + GATE_CSS + '</style>'
            '<div id="tjGate"><div class="sh"><div class="lg">' + lg + '</div>'
            '<h2>أهلاً فيك ب' + html_escape(name) + '</h2>'
            '<p class="sub">' + html_escape(sub_text) + '</p>'
            + btn + '<p class="er" id="tjEr"></p>' + browse_btn + help_link + '</div></div>'
            '<script>(function(){var CID=' + _js(cid) + ',NEXT=' + _js(next_url) + ',BROWSE=' + _js(bool(browse)) + ';'
            'var G=document.getElementById("tjGate");'
            'function lock(on){document.documentElement.style.overflow=on?"hidden":"";}'
            'var SUB0=G.querySelector(".sub").textContent;'
            'window.tjShowGate=function(m){var s=G.querySelector(".sub");if(s)s.textContent=m||SUB0;G.classList.remove("off");lock(true);};'
            'window.tjBrowse=function(){try{sessionStorage.setItem("tj_browse","1")}catch(e){}G.classList.add("off");lock(false);};'
            'if(BROWSE){G.classList.add("off");lock(false);}else{lock(true);}'
            'function cred(r){var er=document.getElementById("tjEr");er.textContent="لحظة…";'
            'fetch("/auth/google/token",{method:"POST",headers:{"Content-Type":"application/json"},credentials:"same-origin",'
            'body:JSON.stringify({credential:r.credential,next:NEXT})}).then(function(x){return x.json()})'
            '.then(function(j){if(j.ok){location.href=j.next;}else{er.textContent=j.error||"تعذّر الدخول";}})'
            '.catch(function(){er.textContent="تعذّر الاتصال، جرّب مرة ثانية";});}'
            'window.tjGisInit=function(){if(!CID||!window.google||!google.accounts)return;'
            'google.accounts.id.initialize({client_id:CID,callback:cred,ux_mode:"popup",auto_select:false,itp_support:true,context:"signin"});'
            'var el=document.getElementById("tjGb");if(!el)return;'
            'google.accounts.id.renderButton(el,{type:"standard",theme:"outline",size:"large",text:"signin_with",shape:"pill",'
            'locale:"ar",logo_alignment:"left",width:Math.min(400,Math.max(240,(el.clientWidth||320)))});};'
            '})();</script>'
            '<script src="https://accounts.google.com/gsi/client" async defer onload="tjGisInit()"></script>')

def _gate_page(next_url, sub_text=None):
    """صفحة دخول مستقلة (لروابط المشاركة والتحميل وملفي)."""
    return ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex"><title>سجّل دخولك</title></head>'
            '<body style="margin:0;min-height:100vh;background:radial-gradient(circle at 30% 20%,#2a3350,#0b0f19 70%)">'
            + _gate_snippet(next_url, browse=False, sub_text=sub_text) + '</body></html>')

def _login_gate_html(next_url="/"):
    return _gate_page(next_url)

@app.route("/auth/google/token", methods=["POST"])
def auth_google_token():
    """دخول بزر جوجل الرسمي: نتحقق من توكن جوجل مباشرة (ما نحتاج Secret)."""
    b = request.get_json(silent=True) or {}
    cred = str(b.get("credential") or "")
    cid = (settings().get("google_client_id") or "").strip()
    if not cid:
        return jsonify(ok=False, error="الأدمن لازم يحط Google Client ID بالإعدادات"), 400
    try:
        with urllib.request.urlopen("https://oauth2.googleapis.com/tokeninfo?id_token=" + urllib.parse.quote(cred), timeout=15) as r:
            info = json.loads(r.read().decode())
    except Exception:
        return jsonify(ok=False, error="تعذّر التحقق من جوجل"), 400
    if info.get("aud") != cid or not info.get("sub") or int(info.get("exp", 0) or 0) < time.time():
        return jsonify(ok=False, error="الدخول غير صالح"), 400
    _login_student(info["sub"], info.get("email", ""), info.get("name", ""), info.get("picture", ""))
    return jsonify(ok=True, next=_safe_next(b.get("next") or "/"))

def _slug(s):
    s = re.sub(r"[^\w\s-]", " ", str(s or ""), flags=re.UNICODE)
    s = re.sub(r"[\s_-]+", "-", s).strip("-")
    return s[:70] or "x"

def _pub_rows():
    d = db()
    cats = [dict(r) for r in d.execute("SELECT id,name,sort FROM categories WHERE active=1 ORDER BY sort,id")]
    grps = [dict(r) for r in d.execute("SELECT id,cat_id,name,sort FROM groups WHERE active=1 ORDER BY sort,id")]
    prods = [dict(r) for r in d.execute("SELECT id,cat_id,group_id,name,descr,file,pages FROM products WHERE active=1 ORDER BY sort,id")]
    return cats, grps, prods

def _u_cat(c): return "/m/%d-%s" % (c["id"], _slug(c["name"]))
def _u_grp(g): return "/g/%d-%s" % (g["id"], _slug(g["name"]))
def _u_prod(p): return "/p/%d-%s" % (p["id"], _slug(p["name"]))

def _render_public(path, title, desc, ld_extra=None, block="", route=None):
    g_ = _gu()
    if g_:
        d = db(); d.execute("UPDATE students SET last_seen=? WHERE sub=?", (int(time.time()), g_["sub"])); d.commit()
    html = PUBLIC_HTML.replace("__DATA__", json.dumps(pub_data(), ensure_ascii=False))
    gu_js = ('<script>window.TJ_USER=' + _js({"name": g_.get("name", ""), "email": g_.get("email", "")} if g_ else None)
             + ';window.TJ_SHARE=' + _js(_share_map()) + ';window.TJ_ROUTE=' + _js(route) + ';</script>')
    # v4.4: منصة مفتوحة بالكامل — بدون بوابة تسجيل دخول أو جوجل (stub آمن لأي استدعاء قديم)
    html = html.replace("</body>", gu_js + '<script>window.tjShowGate=function(){};</script>' + "</body>", 1)
    html = html.replace("<!--SEOBLK-->", block, 1)
    s = settings()
    name = (s.get("store_name") or "Tawjihi").strip()
    base = _site_base().rstrip("/")
    url = base + path
    gv = (s.get("google_verify") or "").strip()
    _m = re.search(r'content=["\']([^"\']+)', gv)
    gv = re.sub(r'[^A-Za-z0-9_\-]', '', _m.group(1) if _m else gv.replace("google-site-verification=", ""))
    logo = (s.get("logo_url") or "").strip()
    if logo and logo.startswith("/"):
        logo = base + logo
    graph = [
        {"@type": "WebSite", "name": name, "alternateName": ["توجيهي", "منصة توجيهي", "Tawjihi"], "url": base + "/", "inLanguage": "ar"},
        {"@type": "EducationalOrganization", "name": name, "alternateName": "توجيهي", "url": base + "/", **({"logo": logo} if logo else {})}]
    graph += (ld_extra or [])
    seo = (
        (f'<meta name="google-site-verification" content="{html_escape(gv)}">' if gv else '') +
        '<script type="application/ld+json">' + _js({"@context": "https://schema.org", "@graph": graph}) + '</script>' +
        (f'<meta property="og:image" content="{html_escape(logo)}">' if logo else '') +
        f'<meta property="og:site_name" content="{html_escape(name)}">' +
        '<meta property="og:locale" content="ar_JO">' +
        f'<title>{html_escape(title)}</title>'
        f'<meta name="description" content="{html_escape(desc[:300])}">'
        f'<link rel="canonical" href="{html_escape(url)}">'
        f'<meta property="og:type" content="website">'
        f'<meta property="og:title" content="{html_escape(title)}">'
        f'<meta property="og:description" content="{html_escape(desc[:300])}">'
        f'<meta property="og:url" content="{html_escape(url)}">'
        f'<meta name="robots" content="index,follow">'
    )
    html = html.replace("<title>Tawjihi</title>", seo, 1)
    return _no_store(Response(html, mimetype="text/html"))

def _crumbs(items):
    """items: [(name, path)] — مسار التنقل + بياناته لجوجل."""
    base = _site_base().rstrip("/")
    links = ' <span>›</span> '.join('<a href="%s">%s</a>' % (html_escape(p), html_escape(n)) for n, p in items)
    ld = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": base + p} for i, (n, p) in enumerate(items)]}
    return '<nav class="bc">' + links + '</nav>', ld

def _li(p, extra=""):
    meta = ("%d صفحة" % p["pages"]) if p.get("pages") else "ملف PDF"
    return '<li><a href="%s">%s</a><small>%s%s</small></li>' % (html_escape(_u_prod(p)), html_escape(p["name"] or ""), meta, extra)

def _store_name():
    n = (settings().get("store_name") or "Tawjihi").strip()
    return n if "توجيهي" in n else "توجيهي " + n

@app.route("/")
def home():
    s = settings()
    tag = (s.get("tagline") or "").strip()
    title = _store_name() + " | منصة التوجيهي الأردني: ملفات وامتحانات وملخصات"
    desc = tag or "منصة توجيهي: ملفات وملخصات وأسئلة وزارية وامتحانات تفاعلية لكل مواد التوجيهي، وفطن AI بيحلّ الأسئلة ويصحّح الامتحان."
    cats, grps, prods = _pub_rows()
    cnt = {}
    for p in prods:
        cnt[p["cat_id"]] = cnt.get(p["cat_id"], 0) + 1
    lis = "".join('<li><a href="%s">%s</a><small>%d ملف</small></li>' % (html_escape(_u_cat(c)), html_escape(c["name"]), cnt.get(c["id"], 0)) for c in cats)
    latest = sorted([p for p in prods if p.get("file")], key=lambda x: -x["id"])[:12]
    block = ('<section class="seoBlk" id="seoBlk"><h1>منصة توجيهي: ملفات وملخصات وامتحانات لكل المواد</h1>'
             + ('<h2>مواد التوجيهي</h2><ul>' + lis + '</ul>' if lis else '')
             + ('<h2>أحدث الملفات</h2><ul>' + "".join(_li(p) for p in latest) + '</ul>' if latest else '') + '</section>')
    return _render_public("/", title, desc, block=block)

def _parse_id(rest):
    m = re.match(r"(\d+)", rest or "")
    return int(m.group(1)) if m else None

@app.route("/m/<path:rest>")
def seo_cat(rest):
    cid = _parse_id(rest)
    cats, grps, prods = _pub_rows()
    c = next((x for x in cats if x["id"] == cid), None)
    if not c:
        return redirect("/", 301)
    path = _u_cat(c)
    if urllib.parse.unquote(request.path) != path:
        return redirect(path, 301)
    gs = [g for g in grps if g["cat_id"] == cid]
    ps = [p for p in prods if p["cat_id"] == cid]
    bc, bld = _crumbs([("الرئيسية", "/"), (c["name"], path)])
    body = ""
    for g in gs:
        gp = [p for p in ps if p["group_id"] == g["id"]]
        body += '<h2><a href="%s">%s</a></h2><ul>%s</ul>' % (html_escape(_u_grp(g)), html_escape(g["name"]), "".join(_li(p) for p in gp))
    direct = [p for p in ps if not p["group_id"] or p["group_id"] not in [g["id"] for g in gs]]
    if direct:
        body += '<h2>ملفات %s</h2><ul>%s</ul>' % (html_escape(c["name"]), "".join(_li(p) for p in direct))
    names = "، ".join(p["name"] for p in ps[:6] if p["name"])
    desc = "ملفات %s توجيهي: %s ملف وملخص وأسئلة%s. تصفّح وحمّل على منصة توجيهي." % (c["name"], len(ps), (" منها " + names) if names else "")
    title = "%s توجيهي | ملخصات وأسئلة وملفات %s - %s" % (c["name"], c["name"], _store_name())
    block = '<section class="seoBlk" id="seoBlk">' + bc + '<h1>%s توجيهي</h1><p>%s</p>' % (html_escape(c["name"]), html_escape(desc)) + body + '</section>'
    return _render_public(path, title, desc, [bld], block, {"t": "cat", "id": cid})

@app.route("/g/<path:rest>")
def seo_grp(rest):
    gid = _parse_id(rest)
    cats, grps, prods = _pub_rows()
    g = next((x for x in grps if x["id"] == gid), None)
    if not g:
        return redirect("/", 301)
    path = _u_grp(g)
    if urllib.parse.unquote(request.path) != path:
        return redirect(path, 301)
    c = next((x for x in cats if x["id"] == g["cat_id"]), {"id": 0, "name": ""})
    ps = [p for p in prods if p["group_id"] == gid]
    items = [("الرئيسية", "/")] + ([(c["name"], _u_cat(c))] if c.get("name") else []) + [(g["name"], path)]
    bc, bld = _crumbs(items)
    desc = "%s - %s توجيهي: %d ملف (%s). تصفّح وحمّل على منصة توجيهي." % (g["name"], c.get("name", ""), len(ps), "، ".join(p["name"] for p in ps[:5] if p["name"]))
    title = "%s - %s توجيهي | %s" % (g["name"], c.get("name", ""), _store_name())
    others = [x for x in grps if x["cat_id"] == g["cat_id"] and x["id"] != gid]
    block = ('<section class="seoBlk" id="seoBlk">' + bc + '<h1>%s - %s توجيهي</h1><p>%s</p><ul>%s</ul>' % (
        html_escape(g["name"]), html_escape(c.get("name", "")), html_escape(desc), "".join(_li(p) for p in ps))
        + ('<h2>وحدات ثانية في %s</h2><ul>%s</ul>' % (html_escape(c.get("name", "")), "".join(
            '<li><a href="%s">%s</a></li>' % (html_escape(_u_grp(x)), html_escape(x["name"])) for x in others)) if others else '')
        + '</section>')
    return _render_public(path, title, desc, [bld], block, {"t": "grp", "id": gid, "cat": g["cat_id"]})

@app.route("/p/<path:rest>")
def seo_prod(rest):
    pid = _parse_id(rest)
    cats, grps, prods = _pub_rows()
    p = next((x for x in prods if x["id"] == pid), None)
    if not p:
        return redirect("/", 301)
    path = _u_prod(p)
    if urllib.parse.unquote(request.path) != path:
        return redirect(path, 301)
    c = next((x for x in cats if x["id"] == p["cat_id"]), {"id": 0, "name": ""})
    g = next((x for x in grps if x["id"] == p["group_id"]), None)
    items = [("الرئيسية", "/")] + ([(c["name"], _u_cat(c))] if c.get("name") else []) + ([(g["name"], _u_grp(g))] if g else []) + [(p["name"], path)]
    bc, bld = _crumbs(items)
    where = " - ".join(x for x in [c.get("name", ""), g["name"] if g else ""] if x)
    desc = (p.get("descr") or "").strip() or ("%s لمادة %s توجيهي%s. تصفّح الملف وحمّله على منصة توجيهي." % (
        p["name"], c.get("name", ""), (" (%d صفحة)" % p["pages"]) if p.get("pages") else ""))
    title = "%s - %s توجيهي | %s" % (p["name"], where or "ملفات", _store_name())
    base = _site_base().rstrip("/")
    res = {"@type": "LearningResource", "name": p["name"], "description": desc, "url": base + path, "inLanguage": "ar",
           "educationalLevel": "توجيهي", "learningResourceType": "ملف PDF", "isAccessibleForFree": True,
           **({"about": c["name"]} if c.get("name") else {}), **({"numberOfPages": p["pages"]} if p.get("pages") else {})}
    sib = [x for x in prods if x["id"] != pid and ((g and x["group_id"] == g["id"]) or (not g and x["cat_id"] == p["cat_id"]))][:12]
    block = ('<section class="seoBlk" id="seoBlk">' + bc + '<h1>%s</h1><p>%s</p>' % (html_escape(p["name"]), html_escape(desc))
             + ('<p><b>المادة:</b> %s</p>' % html_escape(where) if where else '')
             + ('<h2>ملفات ثانية</h2><ul>%s</ul>' % "".join(_li(x) for x in sib) if sib else '') + '</section>')
    return _render_public(path, title, desc, [bld, res], block,
                          {"t": "prod", "id": pid, "grp": p["group_id"] or 0, "cat": p["cat_id"] or 0})

@app.route("/robots.txt")
def robots_txt():
    base = _site_base().rstrip("/")
    body = ("User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /admin/\nDisallow: /api/\nDisallow: /auth/\n"
            "Disallow: /f/\nDisallow: /get/\nDisallow: /me\nDisallow: /files/\n"
            "Allow: /api/data\nAllow: /api/page\n"
            f"Sitemap: {base}/sitemap.xml\n")
    return Response(body, mimetype="text/plain")

@app.route("/sitemap.xml")
def sitemap_xml():
    base = _site_base().rstrip("/")
    cats, grps, prods = _pub_rows()
    urls = [(base + "/", "daily", "1.0")]
    urls += [(base + urllib.parse.quote(_u_cat(c)), "weekly", "0.9") for c in cats]
    urls += [(base + urllib.parse.quote(_u_grp(g)), "weekly", "0.8") for g in grps]
    urls += [(base + urllib.parse.quote(_u_prod(p)), "monthly", "0.7") for p in prods if p.get("file")]
    body = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join("  <url><loc>%s</loc><changefreq>%s</changefreq><priority>%s</priority></url>\n" % (html_escape(u), f, pr) for u, f, pr in urls)
            + '</urlset>\n')
    return Response(body, mimetype="application/xml")

@app.route("/api/data")
def api_data():
    return jsonify(pub_data())

def _qopts(row):
    try:
        o = json.loads(row["opts"] or "[]")
    except Exception:
        o = []
    return [str(x) for x in o if str(x).strip()]

@app.route("/api/exam/<int:eid>")
def api_exam(eid):
    d = db()
    e = d.execute("SELECT * FROM exams WHERE id=? AND active=1", (eid,)).fetchone()
    if not e: abort(404)
    qs = d.execute("SELECT * FROM questions WHERE exam_id=? ORDER BY sort,id", (eid,)).fetchall()
    out = [{"id": q["id"], "text": q["text"], "opts": _qopts(q)} for q in qs if _qopts(q)]
    ex = dict(e)
    return jsonify({
        "id": e["id"], "name": e["name"], "subject": e["subject"], "descr": e["descr"],
        "time_limit": ex.get("time_limit") or 0, "pass_mark": ex.get("pass_mark") or 50,
        "shuffle": ex.get("shuffle", 1), "questions": out, "count": len(out),
    })

@app.route("/api/exam/<int:eid>/submit", methods=["POST"])
def api_exam_submit(eid):
    d = db()
    e = d.execute("SELECT * FROM exams WHERE id=? AND active=1", (eid,)).fetchone()
    if not e: abort(404)
    ans = (request.get_json(force=True) or {}).get("answers", {}) or {}
    qs = d.execute("SELECT * FROM questions WHERE exam_id=? ORDER BY sort,id", (eid,)).fetchall()
    review, correct = [], 0
    for q in qs:
        opts = _qopts(q)
        if not opts: continue
        cidx = q["correct"] if isinstance(q["correct"], int) else 0
        try: cidx = int(q["correct"] or 0)
        except Exception: cidx = 0
        your = ans.get(str(q["id"]))
        try: your = int(your)
        except Exception: your = -1
        ok = (your == cidx)
        if ok: correct += 1
        review.append({"id": q["id"], "text": q["text"], "opts": opts,
                       "correct": cidx, "your": your, "ok": ok,
                       "explain": q["explain"] or ""})
    total = len(review)
    pct = round(correct * 100 / total) if total else 0
    pm = e["pass_mark"] if e["pass_mark"] is not None else 50
    return jsonify({"ok": True, "correct": correct, "total": total,
                    "pct": pct, "passed": pct >= pm, "pass_mark": pm, "review": review})

# ---- توليد أسئلة بالذكاء الاصطناعي (Gemini) ----
def _pdf_text(path):
    try:
        r = subprocess.run(["pdftotext", "-layout", path, "-"],
                           capture_output=True, text=True, timeout=60)
        return (r.stdout or "").strip()
    except Exception:
        return ""

def _pdf_images_b64(path, max_pages=8, width=1000):
    out = []
    try:
        info = subprocess.run(["pdfinfo", path], capture_output=True, text=True, timeout=20).stdout
        m = re.search(r"Pages:\s+(\d+)", info or "")
        pages = int(m.group(1)) if m else 1
        n = max(1, min(pages, max_pages))
        td = tempfile.mkdtemp(prefix="aig_")
        subprocess.run(["pdftoppm", "-png", "-f", "1", "-l", str(n),
                        "-scale-to-x", str(width), "-scale-to-y", "-1",
                        path, os.path.join(td, "p")], timeout=180)
        for f in sorted(glob.glob(os.path.join(td, "p*.png"))):
            try:
                with open(f, "rb") as fh:
                    out.append(base64.b64encode(fh.read()).decode())
            finally:
                try: os.remove(f)
                except Exception: pass
    except Exception:
        pass
    return out

_AI_RR = {"i": 0}
_AI_LOCK = threading.Lock()

def _ai_keys(s):
    # يجمع عدة مفاتيح Gemini: من ai_keys (مفتاح بكل سطر/فاصلة) + القديم ai_key، بدون تكرار
    out = []
    for part in re.split(r"[\s,;]+", (s.get("ai_keys") or "")):
        p = part.strip()
        if p and p not in out:
            out.append(p)
    legacy = (s.get("ai_key") or "").strip()
    if legacy and legacy not in out:
        out.append(legacy)
    return out

def _ai_order(keys):
    # تدوير: يبدأ من مفتاح مختلف كل استدعاء، وبعده الباقي للتحويل عند الفشل (failover)
    if not keys:
        return []
    with _AI_LOCK:
        i = _AI_RR["i"] % len(keys)
        _AI_RR["i"] = (i + 1) % len(keys)
    return keys[i:] + keys[:i]

def _ai_try(keys, fn):
    # يجرّب المفاتيح بالترتيب؛ عند 429 (تجاوز الحد) أو 5xx أو خطأ شبكة ينتقل تلقائياً للمفتاح اللي بعده
    last = None
    for k in _ai_order(keys):
        try:
            return fn(k)
        except urllib.error.HTTPError as ex:
            last = ex
            if getattr(ex, "code", 0) in (429, 500, 502, 503, 504):
                continue
            raise
        except Exception as ex:
            last = ex
            continue
    if last:
        raise last
    raise RuntimeError("no_ai_key")

def _gemini_mcq(key, model, count, text="", images=None):
    prompt = (
        "أنت معلّم خبير. من محتوى الملف الدراسي المرفق، أنشئ %d سؤال اختيار من متعدد "
        "باللغة العربية الفصحى تغطّي أهمّ الأفكار والمعلومات. لكل سؤال أربعة خيارات، "
        "واحد فقط صحيح، والخيارات الخاطئة منطقية وقريبة. تجنّب التكرار. "
        'أعِد JSON فقط بهذا الشكل بالضبط: {"questions":[{"q":"نص السؤال",'
        '"options":["الخيار1","الخيار2","الخيار3","الخيار4"],"answer":0,"why":"سبب صحة الإجابة باختصار"}]} '
        "حيث answer هو رقم موقع الإجابة الصحيحة من 0 إلى 3. لا تكتب أي شيء خارج JSON."
    ) % count
    parts = [{"text": prompt}]
    if text:
        parts.append({"text": "\n\nمحتوى الملف:\n" + text[:40000]})
    for b in (images or []):
        parts.append({"inline_data": {"mime_type": "image/png", "data": b}})
    body = {"contents": [{"parts": parts}],
            "generationConfig": {"temperature": 0.5, "response_mime_type": "application/json"}}
    url = ("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s"
           % (model, key))
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=180) as r:
        resp = json.loads(r.read().decode("utf-8"))
    cand = resp.get("candidates") or []
    if not cand:
        raise RuntimeError("no_candidates")
    txt = (cand[0].get("content", {}).get("parts", [{}])[0].get("text") or "").strip()
    if txt.startswith("```"):
        txt = txt.strip("`")
    try:
        data = json.loads(txt)
    except Exception:
        a, b = txt.find("{"), txt.rfind("}")
        data = json.loads(txt[a:b + 1])
    qs = data.get("questions") if isinstance(data, dict) else data
    return qs or []

@app.route("/admin/api/ai-generate", methods=["POST"])
@need_admin
def ai_generate():
    d = db()
    s = settings()
    keys = _ai_keys(s)
    model = (s.get("ai_model") or "gemini-2.0-flash").strip()
    if not keys:
        return jsonify({"ok": False, "msg": "أضف مفتاح Gemini API من الإعدادات أولاً."})
    body = request.get_json(force=True) or {}
    eid = body.get("exam_id")
    try: count = int(body.get("count") or 20)
    except Exception: count = 20
    count = max(1, min(60, count))
    path = _pdf_path(body.get("file") or "")
    if not path:
        return jsonify({"ok": False, "msg": "ارفع ملف PDF صحيح أولاً."})
    if not d.execute("SELECT id FROM exams WHERE id=?", (eid,)).fetchone():
        return jsonify({"ok": False, "msg": "الامتحان غير موجود."})
    text = _pdf_text(path)
    images = _pdf_images_b64(path, max_pages=8) if len(text) < 200 else []
    try:
        qs = _ai_try(keys, lambda k: _gemini_mcq(k, model, count, text="" if images else text, images=images))
    except urllib.error.HTTPError as ex:
        try: em = ex.read().decode()[:220]
        except Exception: em = str(ex)
        return jsonify({"ok": False, "msg": "خطأ من Gemini: " + em})
    except Exception as ex:
        return jsonify({"ok": False, "msg": "تعذّر التوليد: " + str(ex)[:180]})
    base = (d.execute("SELECT COALESCE(MAX(sort),-1) FROM questions WHERE exam_id=?", (eid,)).fetchone()[0]) + 1
    added = 0
    for i, q in enumerate(qs):
        if not isinstance(q, dict): continue
        tq = str(q.get("q") or q.get("text") or "").strip()
        opts = q.get("options") or q.get("opts") or []
        opts = [str(o).strip() for o in opts if str(o).strip()]
        try: cc = int(q.get("answer", q.get("correct", 0)))
        except Exception: cc = 0
        if not tq or len(opts) < 2: continue
        if cc < 0 or cc >= len(opts): cc = 0
        why = str(q.get("why") or q.get("explain") or "").strip()
        d.execute("INSERT INTO questions(exam_id,text,opts,correct,explain,sort) VALUES(?,?,?,?,?,?)",
                  (eid, tq, json.dumps(opts, ensure_ascii=False), cc, why, base + i))
        added += 1
    d.commit()
    if not added:
        return jsonify({"ok": False, "msg": "ما قدر يطلّع أسئلة من هذا الملف — جرّب ملف فيه نص أوضح."})
    return jsonify({"ok": True, "added": added})

# ---- ملفات مرفوعة + أصول (لوجو) ----
def _safe(name):
    name = os.path.basename(name or "")
    name = re.sub(r"[^\w.\-]", "_", name)   # يحافظ على الأسماء العربية
    name = re.sub(r"_+", "_", name).strip("_")
    return name or "file"

@app.route("/files/<path:name>")
def serve_file(name):
    # الـ PDF محمي بالمقاعد. الشعارات والصور تبقى عامة.
    if name.lower().endswith(".pdf") and not _can_download(name, admin_bypass=True):
        return redirect("/get/" + urllib.parse.quote(name))
    if name.lower().endswith(".pdf"):
        return send_from_directory(UPLOADS, name, as_attachment=False)
    # الصور: أسماؤها فريدة (فيها وقت الرفع)، فبتنحفظ عند الزائر أسبوع وما بتنحمّل كل زيارة
    return _week(send_from_directory(UPLOADS, name, as_attachment=False, max_age=IMG_TTL))

@app.route("/assets/<path:name>")
def serve_asset(name):
    return _week(send_from_directory(ASSETS, name, max_age=IMG_TTL))


IMG_TTL = 7 * 24 * 3600            # أسبوع
_RENDER_LOCK = threading.Semaphore(2)   # أكتر شي صفحتين بنفس الوقت، عشان التلفون ما يختنق


def _week(resp):
    resp.headers["Cache-Control"] = "public, max-age=%d, immutable" % IMG_TTL
    return resp


def _render_page(p, n, w):
    """بترسم صفحة PDF كصورة مرة وحدة، وبتنحفظ بالكاش. الطلبات اللي بعدها بتاخدها جاهزة."""
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1((p + str(os.path.getmtime(p))).encode()).hexdigest()[:12]
    base = os.path.join(CACHE, "%s_%d_%d" % (key, n, w))
    png = base + ".png"
    if os.path.isfile(png) and os.path.getsize(png) > 0:
        return png
    with _RENDER_LOCK:
        if os.path.isfile(png) and os.path.getsize(png) > 0:
            return png
        tmp = base + ".tmp%d" % threading.get_ident()
        subprocess.run(["pdftoppm", "-png", "-f", str(n), "-l", str(n), "-singlefile",
                        "-scale-to-x", str(w), "-scale-to-y", "-1", p, tmp],
                       timeout=90, check=True, capture_output=True)
        os.replace(tmp + ".png", png)
    return png


COVER_WIDTHS = (300,)   # الواجهة بتطلب 240 و260، والسيرفر بيرسمهم 300


def _warm_covers(files):
    """بالخلفية: بتجهّز أغلفة الملفات قبل ما يطلبها أي زائر."""
    def run():
        for f in files:
            p = _pdf_path(f)
            if not p:
                continue
            for w in COVER_WIDTHS:
                try:
                    _render_page(p, 1, w)
                except Exception:
                    pass
    threading.Thread(target=run, daemon=True).start()

# ---- معاينة PDF كصفحات صور (poppler) — يعرض العربي سليم ----
def _pdf_path(f):
    name = os.path.basename(f or "")
    if not name.lower().endswith(".pdf"):
        return None
    p = os.path.join(UPLOADS, name)
    return p if os.path.isfile(p) else None

# ---- مقاعد الملفات: كل PDF له روابط بعدد المقاعد، والدخول بحساب Google ----
def _gu():
    return session.get("gu")

def _owned_seat(fname, sub):
    return db().execute("SELECT * FROM seats WHERE file=? AND sub=? LIMIT 1",
                        (os.path.basename(fname or ""), sub)).fetchone()

def _can_read(fname):
    """المعاينة مفتوحة للكل (حتى اللي عم يتفرّج بدون دخول). التحميل بس اللي بيحتاج دخول ومشاركة."""
    return True

def _safe_next(p):
    p = str(p or "/")
    return p if p.startswith("/") and not p.startswith("//") else "/"

def _site_base():
    b = (settings().get("site_url") or "").strip().rstrip("/")
    return b or ("https://" + request.host)

def _page_msg(msg, code=200):
    html = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>توجيهي</title>'
            '<style>body{font-family:system-ui,sans-serif;background:#f5f7fb;margin:0;display:grid;place-items:center;min-height:100vh}'
            '.b{background:#fff;padding:28px 22px;border-radius:18px;max-width:420px;text-align:center;box-shadow:0 8px 24px #0001;line-height:1.8}'
            '</style></head><body><div class="b"><h3>توجيهي</h3><p>' + html_escape(msg) + '</p>'
            '<p><a href="/">الرجوع للمنصة</a></p></div></body></html>')
    return Response(html, status=code, mimetype="text/html")

def _jwt_payload(tok):
    part = tok.split(".")[1]
    part += "=" * (-len(part) % 4)
    return json.loads(base64.urlsafe_b64decode(part.encode()).decode())

@app.route("/auth/google")
def auth_google():
    s = settings()
    cid = (s.get("google_client_id") or "").strip()
    if not cid:
        return _page_msg("تسجيل الدخول بجوجل مش مفعّل بعد.", 503)
    state = secrets.token_urlsafe(16)
    session["g_state"] = state
    session["next"] = _safe_next(request.args.get("next", "/"))
    q = urllib.parse.urlencode({
        "client_id": cid, "redirect_uri": _site_base() + "/auth/google/callback",
        "response_type": "code", "scope": "openid email profile",
        "state": state, "prompt": "select_account"})
    return redirect("https://accounts.google.com/o/oauth2/v2/auth?" + q)

@app.route("/auth/google/callback")
def auth_google_callback():
    if not request.args.get("state") or request.args.get("state") != session.pop("g_state", None):
        return _page_msg("انتهت صلاحية الدخول. ارجع للرابط وجرّب مرة ثانية.", 400)
    code = request.args.get("code")
    if not code:
        return _page_msg("تم إلغاء تسجيل الدخول.", 400)
    s = settings()
    data = urllib.parse.urlencode({
        "code": code, "client_id": s.get("google_client_id", ""),
        "client_secret": s.get("google_client_secret", ""),
        "redirect_uri": _site_base() + "/auth/google/callback",
        "grant_type": "authorization_code"}).encode()
    try:
        req = urllib.request.Request("https://oauth2.googleapis.com/token", data=data)
        with urllib.request.urlopen(req, timeout=15) as r:
            tok = json.loads(r.read().decode())
        pl = _jwt_payload(tok["id_token"])
    except Exception:
        return _page_msg("تعذّر تسجيل الدخول بجوجل. تأكد من إعدادات الأدمن.", 502)
    _login_student(pl["sub"], pl.get("email", ""), pl.get("name", ""), pl.get("picture", ""))
    return redirect(_safe_next(session.pop("next", "/")))

@app.route("/auth/logout")
def auth_logout():
    session.pop("gu", None); session.pop("okf", None)
    return redirect("/")

def _share_default():
    try:
        return max(0, int(settings().get("share_default") or 5))
    except Exception:
        return 5

def _cap(fname):
    r = db().execute("SELECT goal FROM file_share WHERE file=?", (os.path.basename(fname or ""),)).fetchone()
    if r is not None and r["goal"] is not None:
        return int(r["goal"])
    return _share_default()

def _used(seat_id):
    r = db().execute("SELECT COUNT(*) AS n FROM seat_users WHERE seat_id=?", (seat_id,)).fetchone()
    return int((r["n"] if r else 0) or 0)

def _file_label(fname):
    name = os.path.basename(fname or "")
    d = db()
    r = d.execute("SELECT name FROM products WHERE file=? OR file LIKE ? ORDER BY id LIMIT 1",
                  (name, "%/" + name)).fetchone()
    if r and r["name"]:
        return r["name"]
    b = d.execute("SELECT title FROM books WHERE file=? OR file LIKE ? ORDER BY id LIMIT 1",
                  (name, "%/" + name)).fetchone()
    return (b["title"] if b else "") or name

def _my_seat(fname, create=True):
    """رابط الطالب لهذا الملف (ينعمل تلقائياً أول مرة)."""
    g_ = _gu()
    if not g_:
        return None
    name = os.path.basename(fname or "")
    s = _owned_seat(name, g_["sub"])
    if s is None and create:
        d = db()
        d.execute("INSERT INTO seats(file,label,token,sub,email,name,created,claimed_at) VALUES(?,?,?,?,?,?,?,?)",
                  (name, _file_label(name), secrets.token_urlsafe(12), g_["sub"], g_.get("email", ""),
                   g_.get("name", ""), int(time.time()), int(time.time())))
        d.commit()
        s = _owned_seat(name, g_["sub"])
    return s

def _can_download(fname, admin_bypass=False):
    """التحميل: ملف مجاني (0)، أو الطالب كمّل مشاركاته، أو الادمن فتحله يدوي.
    إذا نفس المتصفح فيه دخول أدمن ودخول جوجل، بنعامله كطالب (عشان تجربة النظام تكون صح).
    الادمن بدون حساب جوجل (أو من لوحة الإدارة) مفتوح له."""
    return True   # v4.4: المنصة مفتوحة بالكامل — كل الملفات قابلة للتحميل بدون دخول أو مشاركة
    g_ = _gu()
    if session.get("admin") and (admin_bypass or not g_):
        return True
    if not g_:
        return False
    cap = _cap(fname)
    if cap <= 0:
        return True
    s = _owned_seat(fname, g_["sub"])
    if s is None:
        return False
    return bool(s["granted"]) or _used(s["id"]) >= cap

CARD_CSS = """body{margin:0;min-height:100vh;background:radial-gradient(circle at 30% 10%,#2a3350,#0b0f19 70%);
font-family:system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif;color:#f1f5f9;direction:rtl}
.wr{max-width:480px;margin:0 auto;padding:28px 16px 40px}
.cd{background:#161b27;border-radius:26px;padding:24px 20px;box-shadow:0 10px 40px rgba(0,0,0,.4);margin-bottom:14px}
h1{font-size:22px;margin:0 0 6px;line-height:1.5}h3{margin:0 0 4px;font-size:17px}
.mu{color:#94a3b8;font-size:15px;line-height:1.8;margin:0}
.big{font-size:44px;font-weight:900;text-align:center;margin:14px 0 2px;color:#d4b483}
.bar{height:12px;background:#273043;border-radius:99px;overflow:hidden;margin:10px 0 16px}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#d4b483,#f5d9a6);border-radius:99px}
.lk{display:flex;gap:8px;align-items:center;background:#0f1420;border:1px solid #273043;border-radius:14px;padding:10px 12px;margin:12px 0}
.lk span{flex:1;direction:ltr;text-align:left;font-size:13px;word-break:break-all;color:#cbd5e1}
.bt{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;box-sizing:border-box;padding:14px;border-radius:999px;
border:0;font-size:16px;font-weight:800;cursor:pointer;text-decoration:none;font-family:inherit;margin-top:10px}
.gd{background:linear-gradient(145deg,#d4b483,#b8935a);color:#1a1408}.wa{background:#25d366;color:#05210f}
.tg{background:#229ed9;color:#fff}.ol{background:transparent;color:#f1f5f9;border:1.5px solid #334155}
.sm{width:auto;padding:8px 14px;font-size:14px;margin:0}
.row{display:flex;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid #232a3a}.row:last-child{border:0}
.row .t{flex:1;min-width:0}.ok{color:#4ade80;font-weight:800}.av{width:56px;height:56px;border-radius:50%;object-fit:cover;background:#273043}
.ttl{display:flex;gap:12px;align-items:center}"""

def _card_page(title, body):
    return ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
            '<title>' + html_escape(title) + '</title><style>' + CARD_CSS + '</style></head><body><div class="wr">'
            + body + '</div></body></html>')

@app.route("/f/<token>")
def seat_open(token):
    """رابط مشاركة الطالب: كل حساب جوجل جديد يفتحه بينحسب له مرة وحدة."""
    d = db()
    seat = d.execute("SELECT * FROM seats WHERE token=?", (token,)).fetchone()
    if not seat:
        return _page_msg("الرابط غير صحيح أو انحذف.", 404)
    g_ = _gu()
    owner = seat["name"] or "صاحبك"
    if not g_:
        return _no_store(Response(_gate_page("/f/" + token,
            "سجّل دخولك بجوجل عشان تنحسب مشاركتك لـ" + owner + "، وبتقدر تتصفّح المنصة."), mimetype="text/html"))
    if not seat["sub"]:  # رابط قديم من الأدمن ما له صاحب: أول واحد يصير صاحبه
        if _owned_seat(seat["file"], g_["sub"]) is None:
            d.execute("UPDATE seats SET sub=?,email=?,name=?,claimed_at=? WHERE id=?",
                      (g_["sub"], g_.get("email", ""), g_.get("name", ""), int(time.time()), seat["id"]))
            d.commit()
        return redirect("/get/" + urllib.parse.quote(seat["file"]))
    if seat["sub"] == g_["sub"]:
        return redirect("/get/" + urllib.parse.quote(seat["file"]))
    cap, used = _cap(seat["file"]), _used(seat["id"])
    seen = d.execute("SELECT 1 FROM seat_users WHERE seat_id=? AND sub=?", (seat["id"], g_["sub"])).fetchone()
    if seen:
        msg = "مشاركتك محسوبة لـ" + owner + " من قبل. شكراً!"
    elif used >= cap:
        msg = owner + " كمّل مشاركاته وفتح الملف. شكراً إلك!"
    else:
        d.execute("INSERT OR IGNORE INTO seat_users(seat_id,sub,name,email,created) VALUES(?,?,?,?,?)",
                  (seat["id"], g_["sub"], g_.get("name", ""), g_.get("email", ""), int(time.time())))
        d.commit()
        msg = "تم احتساب مشاركتك لـ" + owner + ". شكراً!"
    body = ('<div class="cd" style="text-align:center"><div class="big">✓</div><h1>' + html_escape(msg) + '</h1>'
            '<p class="mu">بدك أنت كمان تحمّل الملفات؟ ادخل على المنصة وشارك رابطك.</p>'
            '<a class="bt gd" href="/">ادخل على المنصة</a></div>')
    return _no_store(Response(_card_page("تم", body), mimetype="text/html"))

@app.route("/get/<path:fname>")
def get_file(fname):
    """زر التحميل: إذا كمّل المشاركات بيحمّل، وإلا بيشوف رابطه وكم باقي."""
    name = os.path.basename(fname or "")
    p = os.path.join(UPLOADS, name)
    if not name.lower().endswith(".pdf") or not os.path.isfile(p):
        return _page_msg("الملف مش موجود.", 404)
    if True:   # مفتوح للكل: بدون تسجيل دخول وبدون حد مشاركة
        d = db()
        d.execute("UPDATE products SET downloads=COALESCE(downloads,0)+1 WHERE file=? OR file LIKE ?", (name, "%/" + name))
        d.commit()
        return send_from_directory(UPLOADS, name, as_attachment=True)
    seat = _my_seat(name)
    cap, used = _cap(name), _used(seat["id"])
    left = max(0, cap - used)
    link = _site_base() + "/f/" + seat["token"]
    label = _file_label(name)
    share_txt = "ساعدني أفتح ملف «" + label + "» على منصة توجيهي، افتح الرابط وسجّل دخول بجوجل: " + link
    pct = int(100 * min(used, cap) / cap) if cap else 100
    body = ('<div class="cd"><h1>' + html_escape(label) + '</h1>'
            '<p class="mu">حتى تحمّل هذا الملف، شارك رابطك مع <b>' + str(cap) + '</b> أشخاص. '
            'كل شخص يفتح الرابط ويسجّل دخول بجوجل بينحسب لك مرة وحدة.</p>'
            '<div class="big" id="cnt">' + str(used) + ' من ' + str(cap) + '</div>'
            '<p class="mu" style="text-align:center" id="left">باقي ' + str(left) + '</p>'
            '<div class="bar"><i id="pb" style="width:' + str(pct) + '%"></i></div>'
            '<div class="lk"><span id="lnk">' + html_escape(link) + '</span>'
            '<button class="bt ol sm" onclick="cp()" id="cpb">نسخ</button></div>'
            '<a class="bt wa" target="_blank" rel="noopener" href="https://wa.me/?text=' + urllib.parse.quote(share_txt) + '">شارك على واتساب</a>'
            '<a class="bt tg" target="_blank" rel="noopener" href="https://t.me/share/url?url=' + urllib.parse.quote(link)
            + '&text=' + urllib.parse.quote("ساعدني أفتح ملف «" + label + "» على منصة توجيهي") + '">شارك على تيليجرام</a>'
            '<button class="bt ol" onclick="sh()" id="shb" style="display:none">مشاركة…</button>'
            '</div><a class="bt ol" href="/me">ملفي</a><a class="bt ol" href="/">رجوع للمنصة</a>'
            '<script>var L=' + _js(link) + ',T=' + _js(share_txt) + ';'
            'function cp(){(navigator.clipboard?navigator.clipboard.writeText(L):Promise.reject()).then(function(){document.getElementById("cpb").textContent="انسخ ✓"}).catch(function(){prompt("انسخ الرابط:",L)});}'
            'if(navigator.share){document.getElementById("shb").style.display="flex";}'
            'function sh(){navigator.share({title:"توجيهي",text:T,url:L}).catch(function(){});}'
            'setInterval(function(){fetch("/api/share_status?f=' + urllib.parse.quote(name) + '",{credentials:"same-origin"}).then(function(r){return r.json()}).then(function(j){'
            'if(j.ok){location.reload();return;}document.getElementById("cnt").textContent=j.used+" من "+j.cap;'
            'document.getElementById("left").textContent="باقي "+Math.max(0,j.cap-j.used);'
            'document.getElementById("pb").style.width=Math.min(100,Math.round(100*j.used/Math.max(1,j.cap)))+"%";}).catch(function(){});},8000);'
            '</script>')
    return _no_store(Response(_card_page(label, body), mimetype="text/html"))

def _share_map():
    """لكل ملف PDF: حد المشاركة، وكم شارك الطالب، وإذا التحميل مفتوح."""
    out = {}
    g_ = _gu()
    for r in db().execute("SELECT DISTINCT file FROM products WHERE file IS NOT NULL AND file<>''").fetchall():
        f = os.path.basename(r["file"] or "")
        if not f.lower().endswith(".pdf") or f in out:
            continue
        cap = _cap(f)
        used, opened = 0, cap <= 0 or bool(session.get("admin") and not g_)
        if g_:
            s = _owned_seat(f, g_["sub"])
            if s is not None:
                used = _used(s["id"])
                opened = opened or bool(s["granted"]) or used >= cap
        out[f] = {"cap": cap, "used": used, "open": opened}
    return out

@app.route("/api/my_share")
def api_my_share():
    """بيانات نافذة «لازم تشارك»: رابط الطالب وكم شارك."""
    name = os.path.basename(request.args.get("f", ""))
    if not name.lower().endswith(".pdf") or not os.path.isfile(os.path.join(UPLOADS, name)):
        return jsonify(error="not_found"), 404
    if not _gu():
        return jsonify(login=True)
    cap = _cap(name)
    if _can_download(name):
        return jsonify(ok=True, used=cap, cap=cap, label=_file_label(name), get="/get/" + urllib.parse.quote(name))
    seat = _my_seat(name)
    link = _site_base() + "/f/" + seat["token"]
    label = _file_label(name)
    return jsonify(ok=False, used=_used(seat["id"]), cap=cap, link=link, label=label,
                   text="ساعدني أفتح ملف «" + label + "» على منصة توجيهي، افتح الرابط وسجّل دخول بجوجل: " + link,
                   get="/get/" + urllib.parse.quote(name))

@app.route("/api/share_status")
def share_status():
    name = os.path.basename(request.args.get("f", ""))
    g_ = _gu()
    if not g_:
        return jsonify(ok=False, used=0, cap=_cap(name))
    s = _owned_seat(name, g_["sub"])
    return jsonify(ok=_can_download(name), used=_used(s["id"]) if s else 0, cap=_cap(name))

@app.route("/me")
def my_page():
    g_ = _gu()
    if not g_:
        return _no_store(Response(_gate_page("/me"), mimetype="text/html"))
    d = db()
    st = d.execute("SELECT * FROM students WHERE sub=?", (g_["sub"],)).fetchone()
    pic = (st["picture"] if st else "") or g_.get("picture", "")
    rows = ""
    for s in d.execute("SELECT * FROM seats WHERE sub=? ORDER BY id DESC", (g_["sub"],)).fetchall():
        cap, used = _cap(s["file"]), _used(s["id"])
        done = s["granted"] or cap <= 0 or used >= cap
        st_html = '<span class="ok">مفتوح للتحميل</span>' if done else ('<span class="mu">المشاركات ' + str(used) + ' من ' + str(cap) + '</span>')
        rows += ('<div class="row"><div class="t"><h3>' + html_escape(s["label"] or s["file"]) + '</h3>' + st_html + '</div>'
                 '<a class="bt ' + ('gd' if done else 'ol') + ' sm" href="/get/' + urllib.parse.quote(s["file"]) + '">'
                 + ('حمّل' if done else 'شارك') + '</a></div>')
    if not rows:
        rows = '<p class="mu">لسا ما طلبت أي ملف. افتح أي ملف من المنصة واضغط تحميل.</p>'
    body = ('<div class="cd"><div class="ttl">' + ('<img class="av" src="' + html_escape(pic) + '" alt="">' if pic else '')
            + '<div><h1 style="margin:0">' + html_escape(g_.get("name") or "حسابي") + '</h1>'
            '<p class="mu" style="direction:ltr;text-align:right">' + html_escape(g_.get("email", "")) + '</p></div></div></div>'
            '<div class="cd"><h3 style="margin-bottom:6px">ملفاتي</h3>' + rows + '</div>'
            '<a class="bt ol" href="/">رجوع للمنصة</a><a class="bt ol" href="/auth/logout" style="color:#f87171">تسجيل خروج</a>')
    return _no_store(Response(_card_page("ملفي", body), mimetype="text/html"))

@app.route("/api/pdfinfo")
def api_pdfinfo():
    if not _can_read(request.args.get("f", "")):
        return jsonify({"error": "locked"}), 403
    p = _pdf_path(request.args.get("f", ""))
    if not p:
        return jsonify({"error": "not_found"}), 404
    try:
        out = subprocess.run(["pdfinfo", p], capture_output=True, text=True, timeout=20).stdout
        pages = 0
        for line in out.splitlines():
            if line.startswith("Pages:"):
                pages = int(line.split(":", 1)[1].strip())
        return jsonify({"pages": pages, "can_download": _can_download(request.args.get("f", ""))})
    except FileNotFoundError:
        return jsonify({"error": "poppler_missing"}), 500
    except Exception:
        return jsonify({"error": "failed"}), 500

@app.route("/api/page")
def api_page():
    if not _can_read(request.args.get("f", "")):
        abort(403)
    p = _pdf_path(request.args.get("f", ""))
    if not p:
        abort(404)
    try:
        n = max(1, int(request.args.get("p", 1)))
        w = min(1400, max(300, int(request.args.get("w", 900))))
    except ValueError:
        abort(400)
    try:
        png = _render_page(p, n, w)
    except Exception:
        abort(503)
    return _week(send_from_directory(CACHE, os.path.basename(png), max_age=IMG_TTL))

@app.route("/admin/api/upload", methods=["POST"])
@need_admin
def admin_upload():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "no file"}), 400
    os.makedirs(UPLOADS, exist_ok=True)
    name = str(int(time.time())) + "_" + _safe(f.filename)
    path = os.path.join(UPLOADS, name)
    f.save(path)
    size = os.path.getsize(path)
    pages = _pdf_pages(path) if name.lower().endswith(".pdf") else 0
    if pages:
        _warm_covers([name])
    return jsonify({"ok": True, "url": "/files/" + name, "name": f.filename,
                    "size": size, "pages": pages})

@app.route("/manifest.webmanifest")
def manifest():
    s = settings()
    m = {
        "name": s.get("store_name", "Tawjihi"),
        "short_name": s.get("store_name", "Tawjihi"),
        "description": s.get("tagline", ""),
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0a1020",
        "theme_color": s.get("navy", "#1C2A52"),
        "icons": [
            {"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
            {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
        ],
    }
    return Response(json.dumps(m, ensure_ascii=False), mimetype="application/manifest+json")

@app.route("/sw.js")
def sw():
    js = """
// v2: الصور (الأغلفة، صفحات المعاينة، الشعارات) بتنحفظ عند الزائر أسبوع. بعدها بتتجدد لحالها.
// ما في أي ملف PDF بينحفظ هون، والردود الغلط ما بتنحفظ أبداً (هيك ما بيضل كسر بالصور).
const C='tawjihi-__SWV__', IMG='tawjihi-img-__SWV__', WEEK=7*24*3600*1000, MAX=500;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['/','/assets/page-flip.js'])).catch(()=>{}))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==IMG).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const isImg=u=>u.pathname==='/api/page'||(/^\\/(files|assets|static)\\//.test(u.pathname)&&/\\.(png|jpe?g|webp|gif|svg|ico)$/i.test(u.pathname));
async function trim(c){const ks=await c.keys();for(let i=0;i<ks.length-MAX;i++)await c.delete(ks[i]);}
async function img(req){
  const c=await caches.open(IMG), hit=await c.match(req);
  const at=hit?+(hit.headers.get('x-sw-at')||0):0;
  if(hit&&Date.now()-at<WEEK)return hit;
  try{
    const res=await fetch(req);
    if(res.ok&&res.type==='basic'&&(res.headers.get('content-type')||'').startsWith('image/')){
      const h=new Headers(res.headers);h.set('x-sw-at',String(Date.now()));
      const body=await res.clone().blob();
      await c.put(req,new Response(body,{status:200,statusText:'OK',headers:h}));trim(c);
    }
    return res;
  }catch(err){if(hit)return hit;throw err;}
}
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  if(isImg(u)){e.respondWith(img(e.request));return;}
  if(u.pathname.startsWith('/api/')||u.pathname.startsWith('/admin')||u.pathname.startsWith('/files/')||u.pathname.startsWith('/get/')||u.pathname.startsWith('/f/'))return;
  if(u.pathname.startsWith('/assets/')){e.respondWith(caches.open(C).then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(res=>{if(res.ok)c.put(e.request,res.clone());return res;}))));return;}
  if(e.request.mode==='navigate'&&u.pathname==='/'){e.respondWith(fetch(e.request).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put('/',cp));}return res;}).catch(()=>caches.match('/')));}
});
"""
    # اسم الكاش مربوط برقم النسخة: كل تحديث بيمسح الكاش القديم تلقائياً ويجيب الجديد
    js = js.replace("__SWV__", VERSION.replace(".", "-"))
    resp = Response(js, mimetype="application/javascript")
    resp.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return resp

@app.route("/api/rate/<int:pid>", methods=["POST"])
def api_rate(pid):
    try:
        stars = int(request.get_json(force=True).get("stars", 0))
    except Exception:
        stars = 0
    if stars < 1 or stars > 5:
        return jsonify({"error": "bad"}), 400
    d = db()
    r = d.execute("SELECT 1 FROM products WHERE id=?", (pid,)).fetchone()
    if not r:
        abort(404)
    d.execute("UPDATE products SET rating_sum=COALESCE(rating_sum,0)+?, rating_count=COALESCE(rating_count,0)+1 WHERE id=?", (stars, pid))
    d.commit()
    row = d.execute("SELECT rating_sum,rating_count FROM products WHERE id=?", (pid,)).fetchone()
    return jsonify({"ok": True, "sum": row["rating_sum"], "count": row["rating_count"]})

@app.route("/api/dl/<int:pid>")
def api_dl(pid):
    d = db()
    r = d.execute("SELECT file FROM products WHERE id=?", (pid,)).fetchone()
    if not r or not r["file"]:
        abort(404)
    if os.path.basename(r["file"]).lower().endswith(".pdf") and not _can_download(r["file"]):
        return redirect("/get/" + urllib.parse.quote(os.path.basename(r["file"])))
    d.execute("UPDATE products SET downloads=COALESCE(downloads,0)+1 WHERE id=?", (pid,))
    d.commit()
    name = os.path.basename(r["file"])
    if not os.path.isfile(os.path.join(UPLOADS, name)):
        abort(404)
    return send_from_directory(UPLOADS, name, as_attachment=True)

# ---------------------------------------------------------------- admin auth
# ---- فطن AI: امتحانات لحظية وواجبات من كتب PDF ----
_NB_HITS = {}
_NB_LIMIT_N, _NB_LIMIT_WIN = 12, 600

def _nb_ip():
    return (request.headers.get("CF-Connecting-IP") or request.headers.get("X-Forwarded-For", "").split(",")[0]
            or request.remote_addr or "?").strip()

def _nb_allowed(ip):
    now = time.time()
    arr = [x for x in _NB_HITS.get(ip, []) if now - x < _NB_LIMIT_WIN]
    if len(arr) >= _NB_LIMIT_N:
        _NB_HITS[ip] = arr
        return False
    arr.append(now); _NB_HITS[ip] = arr
    return True

def _nb_pages(path):
    try:
        info = subprocess.run(["pdfinfo", path], capture_output=True, text=True, timeout=20).stdout
        m = re.search(r"Pages:\s+(\d+)", info or "")
        return int(m.group(1)) if m else 0
    except Exception:
        return 0

def _nb_text(path, a, b):
    try:
        r = subprocess.run(["pdftotext", "-layout", "-f", str(a), "-l", str(b), path, "-"],
                           capture_output=True, text=True, timeout=60)
        return (r.stdout or "").strip()
    except Exception:
        return ""

def _nb_call(key, model, prompt, text="", json_mode=True):
    body_text = prompt + ("\n\nنص الكتاب:\n" + text[:900000] if text else "")
    cfg = {"temperature": 0.9}
    if json_mode:
        cfg["response_mime_type"] = "application/json"
    body = {"contents": [{"parts": [{"text": body_text}]}], "generationConfig": cfg}
    url = ("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s"
           % (model, key))
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=180) as r:
        resp = json.loads(r.read().decode("utf-8"))
    cand = resp.get("candidates") or []
    if not cand:
        raise RuntimeError("no_candidates")
    out = (cand[0].get("content", {}).get("parts", [{}])[0].get("text") or "").strip()
    if out.startswith("```"):
        out = out.strip("`")
        if out.lower().startswith("json"):
            out = out[4:]
    return out

def _nb_json(txt):
    try:
        return json.loads(txt)
    except Exception:
        a, b = txt.find("{"), txt.rfind("}")
        return json.loads(txt[a:b + 1])

def _nb_book(book_id):
    row = db().execute("SELECT * FROM books WHERE id=? AND active=1", (book_id,)).fetchone()
    if not row: return None, None
    path = _pdf_path(row["file"] or "")
    return row, path

def _nb_ready(s):
    return _ai_keys(s), (s.get("ai_model") or "gemini-2.0-flash").strip()

PROMPT_NB_EXAM = (
    "أنت معلّم توجيهي خبير. من نص الكتاب المرفق فقط، أنشئ {n} سؤال اختيار من متعدد باللغة العربية الفصحى المبسطة. "
    "رقم الجولة {nonce}: اجعل الأسئلة مختلفة عن أي جولة أخرى. "
    "كل سؤال له 4 خيارات وإجابة صحيحة واحدة فقط. وزّع الأسئلة على كل موضوعات النص، ونوّع الأسلوب (تعريف، تطبيق، مقارنة، استنتاج). "
    "لا تنسخ جملة من النص كسؤال، واجعل الخيارات الخاطئة معقولة. "
    'أعطِ JSON فقط بهذا الشكل: {{"questions":[{{"q":"نص السؤال","options":["أ","ب","ج","د"],"answer":0,"topic":"اسم الموضوع","why":"شرح مختصر للإجابة الصحيحة"}}]}} '
    "حيث answer رقم الخيار الصحيح من 0 إلى 3."
)

PROMPT_NB_SUMMARY = (
    "الطالب أجاب الأسئلة التالية بشكل خاطئ (JSON). اكتب له بالعربية ملخصاً قصيراً من 3 إلى 5 أسطر: "
    "وضّح نقاط ضعفه حسب المواضيع، واشرح له الفكرة الأساسية لكل موضوع بكلمات بسيطة. "
    "أعطِ النص فقط بدون JSON.\n\n"
)

PROMPT_NB_HW = (
    "في نص صفحة من كتاب مدرسي، ابحث عن السؤال رقم {qno} واحله خطوة بخطوة بالعربية، واشرح كل خطوة باختصار. "
    "إذا ما وجدت السؤال بهالصفحة، قل ذلك بوضوح. "
    'أعطِ JSON فقط: {{"found":true,"question":"نص السؤال كما ورد","solution":"الحل"}} أو {{"found":false,"question":"","solution":"ما لقيت السؤال رقم {qno} بهالصفحة"}}.'
)

PROMPT_ASK = (
    "أنت «فطن»، مساعد ذكي لطلاب التوجيهي في الأردن. "
    "جاوب بالعربية بأسلوب واضح وبسيط وودّي، ومنظّم. للمسائل اشرح خطوة بخطوة، وللمفاهيم اعطِ تعريفاً مختصراً ثم مثال. "
    "ركّز على منهاج التوجيهي، وكن دقيقاً؛ إذا ما بتعرف الجواب أو السؤال خارج الدراسة، قل ذلك بلطف ووجّه الطالب للمصدر الصح. "
    "لا تذكر أنك Gemini أو Google؛ أنت «فطن». خلّي الرد مناسب الطول: مختصر للأسئلة البسيطة، ومفصّل للشرح. استعمل تنسيقاً بسيطاً بالأسطر والنقاط عند الحاجة."
)

@app.route("/api/nebras/ask", methods=["POST"])
def api_nebras_ask():
    """محادثة حرة: الطالب يسأل فطن أي سؤال دراسي ويرد عليه (بتدوير مفاتيح Gemini)."""
    s = settings()
    keys, model = _nb_ready(s)
    if not keys:
        return jsonify({"ok": False, "msg": "الخدمة غير مفعّلة بعد."}), 503
    if not _nb_allowed(_nb_ip()):
        return jsonify({"ok": False, "msg": "عملت أسئلة كتير بسرعة، استنى شوي وجرّب."}), 429
    d = request.get_json(silent=True) or {}
    msg = (d.get("message") or "").strip()
    if not msg:
        return jsonify({"ok": False, "msg": "اكتب سؤالك."}), 400
    msg = msg[:2000]
    hist = d.get("history") if isinstance(d.get("history"), list) else []
    convo = ""
    for h in hist[-6:]:
        if not isinstance(h, dict):
            continue
        who = "الطالب" if h.get("role") == "user" else "فطن"
        tx = str(h.get("text") or "")[:1500].strip()
        if tx:
            convo += "%s: %s\n" % (who, tx)
    prompt = PROMPT_ASK + "\n\n" + convo + "الطالب: " + msg + "\nفطن:"
    try:
        ans = _ai_try(keys, lambda k: _nb_call(k, model, prompt, json_mode=False)).strip()
    except urllib.error.HTTPError:
        return jsonify({"ok": False, "msg": "الخدمة مشغولة الآن، جرّب بعد دقيقة."}), 502
    except Exception:
        return jsonify({"ok": False, "msg": "تعذّر الرد، جرّب مرة ثانية."}), 502
    if not ans:
        return jsonify({"ok": False, "msg": "ما قدرت أجاوب، جرّب تصيغ سؤالك بشكل ثاني."}), 502
    return jsonify({"ok": True, "answer": ans})

@app.route("/api/nebras/books")
def api_nebras_books():
    d = db()
    out = []
    for b in d.execute("SELECT * FROM books WHERE active=1 ORDER BY sort,id").fetchall():
        p = _pdf_path(b["file"] or "")
        out.append({"id": b["id"], "subject": b["subject"] or "", "title": b["title"] or "",
                    "pages": _nb_pages(p) if p else 0})
    return jsonify({"books": out})

@app.route("/api/nebras/exam", methods=["POST"])
def api_nebras_exam():
    s = settings()
    keys, model = _nb_ready(s)
    if not keys:
        return jsonify({"ok": False, "msg": "الخدمة غير مفعّلة بعد."}), 503
    if not _nb_allowed(_nb_ip()):
        return jsonify({"ok": False, "msg": "عملت طلبات كتير، جرّب بعد شوي."}), 429
    body = request.get_json(force=True) or {}
    row, path = _nb_book(body.get("book_id"))
    if row and not _can_read(row["file"]):
        return jsonify({"ok": False, "msg": "افتح رابط المقعد الخاص بالملف أولاً."}), 403
    if not row or not path:
        return jsonify({"ok": False, "msg": "الكتاب غير متوفر."}), 404
    total = _nb_pages(path)
    try:
        a, b = int(body.get("from", 1)), int(body.get("to", 1))
        n = int(body.get("count", 10))
    except Exception:
        return jsonify({"ok": False, "msg": "أدخل أرقام صحيحة."}), 400
    if n not in (10, 20, 50): n = 10
    if a < 1 or b > total or a > b:
        return jsonify({"ok": False, "msg": "نطاق الصفحات غير صحيح (من 1 إلى %d)." % total}), 400
    if b - a + 1 > 250:
        return jsonify({"ok": False, "msg": "الحد الأقصى 250 صفحة للامتحان الواحد."}), 400
    text = _nb_text(path, a, b)
    if len(text) < 100:
        return jsonify({"ok": False, "msg": "ما قدرت أقرأ نص من هالصفحات (الكتاب ممكن يكون صور)."}), 422
    try:
        raw = _ai_try(keys, lambda k: _nb_call(k, model, PROMPT_NB_EXAM.format(n=n, nonce=random.randint(1000, 9999)), text))
        qs = _nb_json(raw).get("questions") or []
    except urllib.error.HTTPError as ex:
        return jsonify({"ok": False, "msg": "الخدمة مشغولة الآن، جرّب بعد دقيقة."}), 502
    except Exception:
        return jsonify({"ok": False, "msg": "تعذّر توليد الامتحان، جرّب مرة ثانية."}), 502
    clean = []
    for q in qs:
        if not isinstance(q, dict): continue
        opts = [str(o).strip() for o in (q.get("options") or []) if str(o).strip()]
        question = str(q.get("q") or "").strip()
        try: ans = int(q.get("answer", 0))
        except Exception: ans = 0
        if not question or len(opts) != 4 or not (0 <= ans < 4): continue
        clean.append({"q": question, "options": opts, "answer": ans,
                      "topic": str(q.get("topic") or "عام").strip(), "why": str(q.get("why") or "").strip()})
    if len(clean) < 3:
        return jsonify({"ok": False, "msg": "ما قدرت أطلّع أسئلة كافية، جرّب صفحات أكثر."}), 422
    d = db()
    d.execute("DELETE FROM nebras_attempts WHERE created < ?", (int(time.time()) - 86400,))
    cur = d.execute("INSERT INTO nebras_attempts(data,done,created) VALUES(?,0,?)",
                    (json.dumps({"questions": clean}, ensure_ascii=False), int(time.time())))
    d.commit()
    return jsonify({"ok": True, "attempt_id": cur.lastrowid, "title": row["title"], "from": a, "to": b,
                    "questions": [{"i": i, "q": x["q"], "options": x["options"]} for i, x in enumerate(clean)]})

@app.route("/api/nebras/upload-exam", methods=["POST"])
def api_nebras_upload_exam():
    """الطالب يرفع ملف PDF من عنده، وفطن يطلّعله امتحان منه مباشرةً (الملف مؤقت وبينمسح بعد التوليد)."""
    s = settings()
    keys, model = _nb_ready(s)
    if not keys:
        return jsonify({"ok": False, "msg": "الخدمة غير مفعّلة بعد."}), 503
    if not _nb_allowed(_nb_ip()):
        return jsonify({"ok": False, "msg": "عملت طلبات كتير، جرّب بعد شوي."}), 429
    f = request.files.get("file")
    if not f or not (f.filename or "").lower().endswith(".pdf"):
        return jsonify({"ok": False, "msg": "ارفع ملف PDF."}), 400
    try:
        n = int(request.form.get("count", 10))
    except Exception:
        n = 10
    if n not in (10, 20, 50): n = 10
    tmp = os.path.join(UPLOADS, "stu_" + secrets.token_hex(8) + ".pdf")
    try:
        f.save(tmp)
        if os.path.getsize(tmp) > 25 * 1024 * 1024:
            return jsonify({"ok": False, "msg": "الملف كبير (الحد 25 ميغا)."}), 413
        with open(tmp, "rb") as _h:
            if _h.read(5) != b"%PDF-":
                return jsonify({"ok": False, "msg": "الملف مش PDF صحيح."}), 400
        pages = _nb_pages(tmp)
        if pages and pages > 120:
            return jsonify({"ok": False, "msg": "الملف كبير (الحد 120 صفحة للرفع المباشر)."}), 413
        text = _pdf_text(tmp)
        images = _pdf_images_b64(tmp, max_pages=8) if len(text) < 200 else []
        if len(text) < 100 and not images:
            return jsonify({"ok": False, "msg": "ما قدرت أقرأ محتوى الملف."}), 422
        try:
            qs = _ai_try(keys, lambda k: _gemini_mcq(k, model, n, text="" if images else text, images=images))
        except urllib.error.HTTPError:
            return jsonify({"ok": False, "msg": "الخدمة مشغولة الآن، جرّب بعد دقيقة."}), 502
        except Exception:
            return jsonify({"ok": False, "msg": "تعذّر توليد الامتحان، جرّب مرة ثانية."}), 502
    finally:
        try: os.remove(tmp)
        except Exception: pass
    clean = []
    for q in (qs or []):
        if not isinstance(q, dict): continue
        opts = [str(o).strip() for o in (q.get("options") or []) if str(o).strip()]
        question = str(q.get("q") or "").strip()
        try: ans = int(q.get("answer", 0))
        except Exception: ans = 0
        if not question or len(opts) != 4 or not (0 <= ans < 4): continue
        clean.append({"q": question, "options": opts, "answer": ans,
                      "topic": str(q.get("topic") or "عام").strip(), "why": str(q.get("why") or "").strip()})
    if len(clean) < 3:
        return jsonify({"ok": False, "msg": "ما قدرت أطلّع أسئلة كافية من الملف، جرّب ملف أوضح."}), 422
    d = db()
    d.execute("DELETE FROM nebras_attempts WHERE created < ?", (int(time.time()) - 86400,))
    cur = d.execute("INSERT INTO nebras_attempts(data,done,created) VALUES(?,0,?)",
                    (json.dumps({"questions": clean}, ensure_ascii=False), int(time.time())))
    d.commit()
    return jsonify({"ok": True, "attempt_id": cur.lastrowid, "title": "ملفك",
                    "questions": [{"i": i, "q": x["q"], "options": x["options"]} for i, x in enumerate(clean)]})

@app.route("/api/nebras/exam/<int:aid>/submit", methods=["POST"])
def api_nebras_submit(aid):
    d = db()
    row = d.execute("SELECT * FROM nebras_attempts WHERE id=?", (aid,)).fetchone()
    if not row: return jsonify({"ok": False, "msg": "الامتحان غير موجود."}), 404
    if row["done"]: return jsonify({"ok": False, "msg": "هالامتحان انتهى، ابدأ امتحان جديد."}), 409
    data = json.loads(row["data"])
    qs = data["questions"]
    ans = (request.get_json(force=True) or {}).get("answers") or {}
    review, score, weak = [], 0, {}
    for i, q in enumerate(qs):
        try: your = int(ans.get(str(i)))
        except Exception: your = None
        ok = your == q["answer"]
        if ok: score += 1
        else: weak[q["topic"]] = weak.get(q["topic"], 0) + 1
        review.append({"q": q["q"], "options": q["options"], "your": your, "correct": q["answer"],
                       "why": q["why"], "topic": q["topic"], "ok": ok})
    d.execute("UPDATE nebras_attempts SET done=1 WHERE id=?", (aid,))
    d.commit()
    summary = ""
    wrong = [r for r in review if not r["ok"]]
    if wrong:
        keys, model = _nb_ready(settings())
        if key:
            try:
                summary = _ai_try(keys, lambda k: _nb_call(k, model, PROMPT_NB_SUMMARY + json.dumps(wrong, ensure_ascii=False), json_mode=False)).strip()
            except Exception:
                summary = ""
    weak_topics = sorted(weak, key=weak.get, reverse=True)[:5]
    return jsonify({"ok": True, "score": score, "total": len(qs),
                    "pct": round(score * 100 / max(1, len(qs))), "review": review,
                    "weak_topics": weak_topics, "summary": summary})

@app.route("/api/nebras/homework", methods=["POST"])
def api_nebras_homework():
    s = settings()
    keys, model = _nb_ready(s)
    if not keys:
        return jsonify({"ok": False, "msg": "الخدمة غير مفعّلة بعد."}), 503
    if not _nb_allowed(_nb_ip()):
        return jsonify({"ok": False, "msg": "عملت طلبات كتير، جرّب بعد شوي."}), 429
    body = request.get_json(force=True) or {}
    row, path = _nb_book(body.get("book_id"))
    if row and not _can_read(row["file"]):
        return jsonify({"ok": False, "msg": "افتح رابط المقعد الخاص بالملف أولاً."}), 403
    if not row or not path:
        return jsonify({"ok": False, "msg": "الكتاب غير متوفر."}), 404
    try:
        page, qno = int(body.get("page")), int(body.get("qno"))
    except Exception:
        return jsonify({"ok": False, "msg": "أدخل رقم الصفحة ورقم السؤال."}), 400
    total = _nb_pages(path)
    if page < 1 or page > total or qno < 1 or qno > 200:
        return jsonify({"ok": False, "msg": "رقم الصفحة أو السؤال غير صحيح."}), 400
    text = _nb_text(path, page, page)
    if len(text) < 30:
        return jsonify({"ok": False, "msg": "ما في نص قابل للقراءة بهالصفحة."}), 422
    try:
        res = _nb_json(_ai_try(keys, lambda k: _nb_call(k, model, PROMPT_NB_HW.format(qno=qno), text)))
    except Exception:
        return jsonify({"ok": False, "msg": "تعذّر الحل الآن، جرّب مرة ثانية."}), 502
    return jsonify({"ok": True, "found": bool(res.get("found")),
                    "question": str(res.get("question") or ""), "solution": str(res.get("solution") or "")})

# ---- صفحة إدارة المقاعد: ملف + عدد مقاعد = روابط خاصة ----
SEATS_HTML = r"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>المقاعد — توجيهي</title>
<style>
*{box-sizing:border-box}body{font-family:system-ui,sans-serif;background:#f4f6fb;margin:0;padding:16px;color:#14213d}
h2{margin:6px 0 14px}.card{background:#fff;border-radius:14px;padding:14px;margin-bottom:14px;box-shadow:0 2px 10px #0001}
label{display:block;font-size:13px;color:#475569;margin:8px 0 4px}
input,select,button{width:100%;padding:10px;border-radius:10px;border:1px solid #cbd5e1;font-size:15px}
button{background:#2563eb;color:#fff;border:0;font-weight:700;margin-top:10px;cursor:pointer}
button.ghost{background:#e2e8f0;color:#14213d;width:auto;padding:6px 10px;font-size:13px;margin:2px}
button.red{background:#dc2626;width:auto;padding:6px 10px;font-size:13px;margin:2px}
table{width:100%;border-collapse:collapse;font-size:13px}th,td{padding:8px;border-bottom:1px solid #e2e8f0;text-align:right;vertical-align:top}
.free{color:#16a34a;font-weight:700}.taken{color:#b45309;font-weight:700}.lnk{word-break:break-all;direction:ltr;font-size:12px;color:#1d4ed8}
#msg{padding:10px;border-radius:10px;display:none;margin-bottom:10px}
</style></head><body>
<h2>المقاعد والملفات</h2>
<div id="msg"></div>
<div class="card">
  <label>ارفع PDF جديد (اختياري)</label>
  <input type="file" id="up" accept="application/pdf">
  <button class="ghost" onclick="upload()">رفع الملف</button>
  <hr style="border:0;border-top:1px solid #e2e8f0;margin:12px 0">
  <label>اختر الملف</label>
  <select id="file"></select>
  <label>اسم يظهر للإدارة (مثلاً: كتاب الفيزياء الوحدة 1)</label>
  <input id="label" placeholder="اسم الملف">
  <label>عدد المقاعد</label>
  <input id="count" type="number" min="1" max="500" value="6">
  <button onclick="create()">أنشئ الروابط</button>
  <p style="font-size:12px;color:#64748b">رابط تسجيل جوجل المطلوب في Google Cloud: <span class="lnk" id="cb"></span></p>
</div>
<div class="card">
  <label>إعداد المشاركة للملف المختار</label>
  <label>عدد المشاركات المطلوبة لفتح التحميل للزبون (كل حساب جوجل يحسب مرة وحدة)</label>
  <input id="goal" type="number" min="1" max="50" value="5">
  <button onclick="saveShare()">احفظ إعداد المشاركة</button>
</div>
<div class="card">
  <table><thead><tr><th>الملف</th><th>الحالة</th><th>المالك والمشاركات</th><th>الرابط</th><th></th></tr></thead>
  <tbody id="rows"></tbody></table>
</div>
<script>
const BASE = "__BASE__";
document.getElementById('cb').textContent = BASE + "/auth/google/callback";
function say(t, ok){const m=document.getElementById('msg');m.textContent=t;m.style.display='block';m.style.background=ok?'#dcfce7':'#fee2e2';}
async function api(url, body){
  const r = await fetch(url, {method: body?'POST':'GET', headers: body?{'Content-Type':'application/json'}:{}, body: body?JSON.stringify(body):undefined});
  const j = await r.json().catch(()=>({}));
  if(!r.ok) throw new Error(j.msg || j.error || ('خطأ ' + r.status));
  return j;
}
async function loadFiles(){
  const j = await api('/admin/seats/files');
  document.getElementById('file').innerHTML = j.files.map(f=>'<option value="'+f+'">'+f+'</option>').join('');
}
async function upload(){
  const f = document.getElementById('up').files[0];
  if(!f){ say('اختار ملف أولاً', false); return; }
  const fd = new FormData(); fd.append('file', f);
  const r = await fetch('/admin/api/upload', {method:'POST', body: fd});
  const j = await r.json().catch(()=>({}));
  if(!r.ok || !j.ok){ say('فشل الرفع: ' + (j.error || r.status), false); return; }
  say('تم الرفع. اختاره من القائمة.', true); await loadFiles();
}
async function create(){
  try{
    const file = document.getElementById('file').value;
    const label = document.getElementById('label').value.trim();
    const count = parseInt(document.getElementById('count').value, 10) || 0;
    await api('/admin/seats/create', {file, label, count});
    say('تم إنشاء ' + count + ' رابط.', true); loadSeats();
  }catch(e){ say(e.message, false); }
}
let GOALS = {};
function fillShare(){
  const c = GOALS[document.getElementById('file').value];
  document.getElementById('goal').value = c ? c.goal : 5;
}
document.getElementById('file').onchange = fillShare;
async function saveShare(){
  try{
    const file = document.getElementById('file').value;
    const goal = parseInt(document.getElementById('goal').value, 10) || 0;
    await api('/admin/seats/share', {file, goal});
    say('تم حفظ العدد.', true); loadSeats();
  }catch(e){ say(e.message, false); }
}
async function loadSeats(){
  const j = await api('/admin/seats/data');
  GOALS = j.goals || {};
  fillShare();
  const rows = j.seats.map(s=>{
    const st = s.sub ? '<span class="taken">مستخدم</span>' : '<span class="free">فاضي</span>';
    const owner = s.sub ? '<div>'+(s.name||'')+' <small>'+(s.email||'')+'</small></div>' : '';
    const sh = s.sub ? '<div><small>المشاركات: '+s.used+' / '+s.cap+'</small></div>' : '';
    const link = BASE + '/f/' + s.token;
    return '<tr><td>'+(s.label||s.file)+'<br><small>'+s.file+'</small></td><td>'+st+'</td><td>'+owner+sh+'</td>'+
      '<td><span class="lnk">'+link+'</span><br><button class="ghost" onclick="navigator.clipboard&&navigator.clipboard.writeText(\''+link+'\')">نسخ</button></td>'+
      '<td>'+(s.sub?'<button class="ghost" onclick="act(\'release\','+s.id+')">فك الحجز</button>':'')+
      '<button class="red" onclick="act(\'delete\','+s.id+')">حذف</button></td></tr>';
  }).join('');
  document.getElementById('rows').innerHTML = rows || '<tr><td colspan="5">ما في روابط بعد</td></tr>';
}
async function act(a, id){
  if(a==='delete' && !confirm('تحذف هذا الرابط؟')) return;
  try{ await api('/admin/seats/'+a, {id}); loadSeats(); }catch(e){ say(e.message, false); }
}
loadFiles().then(loadSeats).catch(e=>say(e.message,false));
</script></body></html>"""


STUDENTS_HTML = r"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>طلابك</title>
<style>
body{font-family:system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif;background:#f1f5f9;margin:0;color:#0f172a}
.wr{max-width:980px;margin:0 auto;padding:16px}
.hd{display:flex;align-items:center;gap:10px;margin-bottom:12px}.hd h2{margin:0;flex:1}
a.bk{color:#1d4ed8;text-decoration:none;font-weight:700}
.card{background:#fff;border-radius:16px;padding:16px;margin-bottom:14px;box-shadow:0 2px 10px rgba(0,0,0,.05)}
.card h3{margin:0 0 10px}
input{padding:9px 10px;border:1px solid #cbd5e1;border-radius:10px;font-size:15px;font-family:inherit}
input[type=number]{width:64px}td b{word-break:break-all}
button{padding:8px 14px;border:0;border-radius:10px;background:#1d4ed8;color:#fff;font-weight:700;cursor:pointer;font-family:inherit}
button.gh{background:#e2e8f0;color:#0f172a}button.gr{background:#16a34a}
.tw{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:14px}th,td{padding:9px 6px;border-bottom:1px solid #e2e8f0;text-align:right;vertical-align:middle}
th{color:#64748b;font-weight:600}
.stu{display:flex;gap:10px;align-items:center}.stu img,.stu .ph{width:38px;height:38px;border-radius:50%;object-fit:cover;background:#e2e8f0;display:grid;place-items:center;font-weight:800}
.fl{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:4px 0}
.pill{display:inline-block;padding:3px 10px;border-radius:99px;background:#f1f5f9;font-size:13px}
.pill.ok{background:#dcfce7;color:#166534;font-weight:700}
small{color:#64748b}#msg{display:none;padding:10px;border-radius:10px;margin-bottom:10px}
.grp{margin:14px 0 6px;padding:6px 10px;background:#eef2ff;border-radius:10px;font-weight:800;color:#3730a3}
.fr{display:flex;gap:8px;align-items:center;padding:8px 4px;border-bottom:1px solid #e2e8f0}.fr .n{flex:1;min-width:0}
.fr .n b{display:block;word-break:break-word}.fr a{font-size:13px;color:#1d4ed8;text-decoration:none;white-space:nowrap}
.stats{display:flex;gap:10px;flex-wrap:wrap}.st{flex:1;min-width:120px;background:#f8fafc;border-radius:12px;padding:12px;text-align:center}
.st b{display:block;font-size:24px}
</style></head><body><div class="wr">
<div class="hd"><h2>طلابك</h2><a class="bk" href="/admin">لوحة الإدارة ›</a></div><script>if(location.search.indexOf('embed')>-1){document.write('<style>.hd{display:none}.wr{padding:0}body{background:transparent}</style>');}</script>
<div id="msg"></div>
<div class="card"><div class="stats">
 <div class="st"><b id="sN">0</b><small>طالب</small></div>
 <div class="st"><b id="sT">0</b><small>دخلوا اليوم</small></div>
 <div class="st"><b id="sU">0</b><small>ملف انفتح بالمشاركة</small></div>
</div></div>
<div class="card"><h3>المشاركات المطلوبة للتحميل</h3>
 <p><small>كل ملف PDF بيحتاج عدد مشاركات حتى يتحمّل. كل حساب جوجل يفتح رابط الطالب بينحسب مرة وحدة. <b>0</b> = التحميل مجاني.</small></p>
 <div class="fl">الرقم الافتراضي لكل الملفات: <input type="number" id="def" min="0" max="50"> <button onclick="saveDef()">حفظ</button></div>
 <input id="fq" placeholder="ابحث عن ملف أو قسم" style="width:100%;box-sizing:border-box;margin:8px 0" oninput="drawF()">
 <div id="files"></div>
 <details id="orph" style="margin-top:12px"><summary style="cursor:pointer;font-weight:700"></summary>
  <p><small>هاي ملفات PDF موجودة على الجوال بس مش مربوطة بأي ملف بالمنصة ولا بكتب فطن (غالباً رفعتها وبعدين حذفت الملف أو بدلته). الطلاب ما بيشوفوها.</small></p>
  <button style="background:#dc2626" onclick="clean()">احذف الملفات غير المستخدمة</button>
  <div id="orl" style="margin-top:8px"></div></details>
</div>
<div class="card"><h3>كل الطلاب</h3>
 <input id="q" placeholder="ابحث بالاسم أو الإيميل" style="width:100%;box-sizing:border-box;margin-bottom:8px" oninput="drawS()">
 <div class="tw"><table><thead><tr><th>الطالب</th><th>ملفاته</th><th>آخر دخول</th></tr></thead><tbody id="stu"></tbody></table></div>
</div></div>
<script>
let D={files:[],students:[],share_default:5};
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function say(t,ok){const m=document.getElementById('msg');m.textContent=t;m.style.display='block';m.style.background=ok?'#dcfce7':'#fee2e2';setTimeout(()=>m.style.display='none',2500);}
async function api(u,b){const r=await fetch(u,{method:b?'POST':'GET',headers:b?{'Content-Type':'application/json'}:{},body:b?JSON.stringify(b):undefined});const j=await r.json().catch(()=>({}));if(!r.ok)throw new Error(j.msg||j.error||('خطأ '+r.status));return j;}
function ago(t){if(!t)return '—';const s=Date.now()/1000-t;if(s<60)return 'الآن';if(s<3600)return 'قبل '+Math.round(s/60)+' د';if(s<86400)return 'قبل '+Math.round(s/3600)+' س';return 'قبل '+Math.round(s/86400)+' يوم';}
function fRow(f){const i=D.files.indexOf(f);return '<div class="fr"><div class="n"><b>'+esc(f.label)+'</b>'+
 '<a href="/files/'+encodeURIComponent(f.file)+'" target="_blank">عرض الملف</a></div>'+
 '<input type="number" min="0" max="50" id="g'+i+'" value="'+(f.goal==null?'':f.goal)+'" placeholder="'+D.share_default+'">'+
 '<button onclick="saveF('+i+')">حفظ</button></div>';}
function drawF(){if(document.activeElement!==document.getElementById('def'))document.getElementById('def').value=D.share_default;
 const q=(document.getElementById('fq').value||'').trim().toLowerCase();
 const L=D.files.filter(f=>f.kind!=='orphan'&&(!q||(f.label+' '+f.where).toLowerCase().includes(q)));
 let h='',last=null;L.forEach(f=>{if(f.where!==last){h+='<div class="grp">'+esc(f.where)+'</div>';last=f.where;}h+=fRow(f);});
 document.getElementById('files').innerHTML=h||'<small>ما في ملفات.</small>';
 const O=D.files.filter(f=>f.kind==='orphan');const od=document.getElementById('orph');od.style.display=O.length?'':'none';
 od.querySelector('summary').textContent='ملفات قديمة مش مستخدمة ('+O.length+')';
 document.getElementById('orl').innerHTML=O.map(f=>'<div class="fr"><div class="n"><small>'+esc(f.file)+'</small></div><a href="/files/'+encodeURIComponent(f.file)+'" target="_blank">عرض</a></div>').join('');}
async function clean(){if(!confirm('بدك تحذف كل الملفات القديمة غير المستخدمة نهائياً؟ ما بترجع.'))return;try{const j=await api('/admin/students/clean',{});say('انحذف '+j.deleted+' ملف',true);load();}catch(e){say(e.message,false);}}
function drawS(){const q=document.getElementById('q').value.trim().toLowerCase();
 const L=D.students.filter(s=>!q||(s.name+' '+s.email).toLowerCase().includes(q));
 document.getElementById('stu').innerHTML=L.map(s=>'<tr><td><div class="stu">'+(s.picture?'<img src="'+esc(s.picture)+'">':'<span class="ph">'+esc((s.name||'?').slice(0,1))+'</span>')+
 '<div><b>'+esc(s.name||'—')+'</b><br><small dir="ltr">'+esc(s.email)+'</small></div></div></td><td>'+
 (s.seats.length?s.seats.map(x=>'<div class="fl"><span class="pill'+(x.open?' ok':'')+'">'+esc(x.label)+' · '+(x.open?'مفتوح':x.used+' من '+x.cap)+'</span>'+
 (x.open?'':'<button class="gr" onclick="act(\'grant\','+x.id+')">افتحله</button>')+
 '<button class="gh" onclick="act(\'reset\','+x.id+')">صفّر</button></div>').join(''):'<small>ما طلب ملفات بعد</small>')+
 '</td><td><small>'+ago(s.last_seen)+'</small></td></tr>').join('')||'<tr><td colspan="3"><small>ما في طلاب بعد.</small></td></tr>';}
async function load(){D=await api('/admin/students/data');
 document.getElementById('sN').textContent=D.students.length;
 const day=Date.now()/1000-86400;document.getElementById('sT').textContent=D.students.filter(s=>s.last_seen>day).length;
 document.getElementById('sU').textContent=D.students.reduce((a,s)=>a+s.seats.filter(x=>x.open).length,0);
 drawF();drawS();}
async function saveF(i){try{const v=document.getElementById('g'+i).value;await api('/admin/seats/share',{file:D.files[i].file,goal:v===''?null:parseInt(v,10)});say('تم الحفظ',true);load();}catch(e){say(e.message,false);}}
async function saveDef(){try{await api('/admin/students/default',{goal:parseInt(document.getElementById('def').value,10)});say('تم الحفظ',true);load();}catch(e){say(e.message,false);}}
async function act(a,id){if(a==='reset'&&!confirm('تصفّر مشاركات هذا الملف للطالب؟'))return;try{await api('/admin/seats/'+a,{id});load();}catch(e){say(e.message,false);}}
load().catch(e=>say(e.message,false));
</script></body></html>"""

@app.route("/admin/students")
def admin_students_page():
    if not session.get("admin"):
        return _no_store(Response(LOGIN_HTML, mimetype="text/html"))
    return _no_store(Response(STUDENTS_HTML, mimetype="text/html"))

@app.route("/admin/students/data")
@need_admin
def admin_students_data():
    d = db()
    goals = {r["file"]: r["goal"] for r in d.execute("SELECT file, goal FROM file_share").fetchall()}
    on_disk = set(f for f in os.listdir(UPLOADS) if f.lower().endswith(".pdf")) if os.path.isdir(UPLOADS) else set()
    out_files, used = [], set()
    for r in d.execute("""SELECT p.name, p.file, c.name AS cat, g.name AS grp, c.sort AS cs, g.sort AS gs, p.sort AS ps
                          FROM products p LEFT JOIN categories c ON c.id=p.cat_id LEFT JOIN groups g ON g.id=p.group_id
                          WHERE p.file IS NOT NULL AND p.file<>'' ORDER BY c.sort, c.id, g.sort, g.id, p.sort, p.id""").fetchall():
        f = os.path.basename(r["file"] or "")
        if not f.lower().endswith(".pdf") or f not in on_disk or f in used:
            continue
        used.add(f)
        where = " › ".join(x for x in [r["cat"], r["grp"]] if x) or "بدون قسم"
        out_files.append({"file": f, "label": r["name"] or f, "where": where, "kind": "product", "goal": goals.get(f)})
    for r in d.execute("SELECT title, subject, file FROM books ORDER BY sort, id").fetchall():
        f = os.path.basename(r["file"] or "")
        if f in on_disk and f not in used:
            used.add(f)
            out_files.append({"file": f, "label": r["title"] or f, "where": "كتب فطن" + (" › " + r["subject"] if r["subject"] else ""),
                              "kind": "book", "goal": goals.get(f)})
    for f in sorted(on_disk - used):
        out_files.append({"file": f, "label": f, "where": "", "kind": "orphan", "goal": goals.get(f)})
    seats_by = {}
    for s in d.execute("SELECT * FROM seats WHERE sub IS NOT NULL ORDER BY id DESC").fetchall():
        cap, used = _cap(s["file"]), _used(s["id"])
        seats_by.setdefault(s["sub"], []).append({"id": s["id"], "file": s["file"], "label": s["label"] or _file_label(s["file"]),
            "used": used, "cap": cap, "open": bool(s["granted"]) or cap <= 0 or used >= cap})
    studs = []
    for r in d.execute("SELECT * FROM students ORDER BY last_seen DESC").fetchall():
        x = dict(r); x["seats"] = seats_by.get(r["sub"], []); studs.append(x)
    return jsonify({"files": out_files, "students": studs, "share_default": _share_default()})

@app.route("/admin/students/default", methods=["POST"])
@need_admin
def admin_students_default():
    b = request.get_json(silent=True) or {}
    try: v = int(b.get("goal"))
    except Exception: return jsonify({"msg": "اكتب رقم"}), 400
    if v < 0 or v > 50:
        return jsonify({"msg": "الرقم لازم يكون بين 0 و 50"}), 400
    d = db(); d.execute("INSERT OR REPLACE INTO settings(k,v) VALUES('share_default',?)", (str(v),)); d.commit()
    return jsonify({"ok": True})

@app.route("/admin/students/clean", methods=["POST"])
@need_admin
def admin_students_clean():
    """يحذف ملفات PDF المرفوعة اللي مش مربوطة بأي ملف بالمنصة ولا بكتب فطن."""
    d = db()
    refs = set()
    for t in ("products", "books"):
        for r in d.execute("SELECT file FROM %s WHERE file IS NOT NULL AND file<>''" % t).fetchall():
            refs.add(os.path.basename(r["file"]))
    n = 0
    for f in os.listdir(UPLOADS):
        if f.lower().endswith(".pdf") and f not in refs:
            try:
                os.remove(os.path.join(UPLOADS, f)); n += 1
            except Exception:
                pass
    return jsonify({"ok": True, "deleted": n})

@app.route("/admin/seats/grant", methods=["POST"])
@need_admin
def admin_seats_grant():
    b = request.get_json(silent=True) or {}
    d = db(); d.execute("UPDATE seats SET granted=1 WHERE id=?", (b.get("id"),)); d.commit()
    return jsonify({"ok": True})

@app.route("/admin/seats/reset", methods=["POST"])
@need_admin
def admin_seats_reset():
    b = request.get_json(silent=True) or {}
    d = db(); d.execute("DELETE FROM seat_users WHERE seat_id=?", (b.get("id"),))
    d.execute("UPDATE seats SET granted=0 WHERE id=?", (b.get("id"),)); d.commit()
    return jsonify({"ok": True})

@app.route("/admin/seats")
def admin_seats_page():
    return redirect("/admin/students")

@app.route("/admin/seats/files")
@need_admin
def admin_seats_files():
    files = sorted(f for f in os.listdir(UPLOADS) if f.lower().endswith(".pdf")) if os.path.isdir(UPLOADS) else []
    return jsonify({"files": files})

@app.route("/admin/seats/data")
@need_admin
def admin_seats_data():
    d = db()
    seats = []
    for r in d.execute("SELECT * FROM seats ORDER BY file, id").fetchall():
        s = dict(r)
        s["used"] = _used(s["id"])
        s["cap"] = _cap(s["file"])
        s["sharers"] = [dict(u) for u in d.execute(
            "SELECT sub,name,email FROM seat_users WHERE seat_id=? ORDER BY created", (s["id"],)).fetchall()]
        seats.append(s)
    goals = {r["file"]: {"goal": r["goal"]} for r in d.execute("SELECT * FROM file_share").fetchall()}
    return jsonify({"seats": seats, "goals": goals})

@app.route("/admin/seats/share", methods=["POST"])
@need_admin
def admin_seats_share():
    b = request.get_json(silent=True) or {}
    f = os.path.basename(b.get("file") or "")
    if not f or not os.path.isfile(os.path.join(UPLOADS, f)):
        return jsonify({"msg": "اختار ملف PDF موجود"}), 400
    d = db()
    if b.get("goal") is None:
        d.execute("DELETE FROM file_share WHERE file=?", (f,)); d.commit()
        return jsonify({"ok": True})
    try: goal = int(b.get("goal"))
    except Exception: goal = -1
    if goal < 0 or goal > 50:
        return jsonify({"msg": "عدد المشاركات لازم يكون بين 0 و 50"}), 400
    d.execute("INSERT INTO file_share(file,goal,code) VALUES(?,?,'') ON CONFLICT(file) DO UPDATE SET goal=excluded.goal", (f, goal))
    d.commit()
    return jsonify({"ok": True})

@app.route("/admin/seats/create", methods=["POST"])
@need_admin
def admin_seats_create():
    b = request.get_json(silent=True) or {}
    f = os.path.basename(b.get("file") or "")
    if not f or not os.path.isfile(os.path.join(UPLOADS, f)):
        return jsonify({"msg": "اختار ملف PDF موجود"}), 400
    try: n = int(b.get("count") or 0)
    except Exception: n = 0
    if n < 1 or n > 500:
        return jsonify({"msg": "عدد المقاعد لازم يكون بين 1 و 500"}), 400
    label = str(b.get("label") or f).strip()[:120]
    d = db()
    now = int(time.time())
    for _ in range(n):
        d.execute("INSERT INTO seats(file,label,token,created) VALUES(?,?,?,?)",
                  (f, label, secrets.token_urlsafe(16), now))
    d.commit()
    return jsonify({"ok": True, "created": n})

@app.route("/admin/seats/release", methods=["POST"])
@need_admin
def admin_seats_release():
    b = request.get_json(silent=True) or {}
    d = db()
    d.execute("UPDATE seats SET sub=NULL,email=NULL,name=NULL,claimed_at=0 WHERE id=?", (b.get("id"),))
    d.execute("DELETE FROM seat_users WHERE seat_id=?", (b.get("id"),))
    d.commit()
    return jsonify({"ok": True})

@app.route("/admin/seats/delete", methods=["POST"])
@need_admin
def admin_seats_delete():
    b = request.get_json(silent=True) or {}
    d = db(); d.execute("DELETE FROM seat_users WHERE seat_id=?", (b.get("id"),)); d.execute("DELETE FROM seats WHERE id=?", (b.get("id"),)); d.commit()
    return jsonify({"ok": True})

@app.route("/admin")
def admin():
    if not session.get("admin"):
        return _no_store(Response(LOGIN_HTML, mimetype="text/html"))
    html = ADMIN_HTML.replace("__VER__", VERSION)
    return _no_store(Response(html, mimetype="text/html"))

@app.route("/admin/login", methods=["POST"])
def admin_login():
    p = (request.form.get("pass") or request.json.get("pass") if request.is_json else request.form.get("pass")) or ""
    if p == settings().get("admin_pass"):
        session["admin"] = True
        return redirect("/admin")
    return Response(LOGIN_HTML.replace("<!--ERR-->", '<div class="err">كلمة السر غلط</div>'), mimetype="text/html")

@app.route("/admin/logout")
def admin_logout():
    session.clear(); return redirect("/admin")

# ---------------------------------------------------------------- admin API
@app.route("/admin/api/all")
@need_admin
def admin_all():
    d = db()
    def rows(q): return [dict(r) for r in d.execute(q)]
    return jsonify({
        "settings": settings(),
        "announcements": rows("SELECT * FROM announcements ORDER BY sort,id"),
        "slides": rows("SELECT * FROM slides ORDER BY sort,id"),
        "categories": rows("SELECT * FROM categories ORDER BY sort,id"),
        "groups": rows("SELECT * FROM groups ORDER BY sort,id"),
        "products": rows("SELECT * FROM products ORDER BY sort,id"),
        "supports": rows("SELECT * FROM supports ORDER BY sort,id"),
        "exams": rows("SELECT * FROM exams ORDER BY sort,id"),
        "questions": rows("SELECT * FROM questions ORDER BY sort,id"),
        "books": rows("SELECT * FROM books ORDER BY sort,id"),
    })

TABLES = {
    "announcements": ["title","body","active","sort"],
    "slides": ["title","subtitle","image","link","active","sort"],
    "categories": ["name","emoji","image","active","sort"],
    "groups": ["cat_id","name","image","active","sort"],
    "supports": ["label","value","active","sort"],
    "products": ["cat_id","group_id","name","descr","price","image","file","wa","pages","size","active","sort"],
    "exams": ["name","subject","descr","time_limit","pass_mark","shuffle","image","active","sort"],
    "questions": ["exam_id","text","opts","correct","explain","sort"],
    "books": ["subject","title","file","active","sort"],
}

@app.route("/admin/api/<table>/save", methods=["POST"])
@need_admin
def admin_save(table):
    if table not in TABLES: abort(404)
    cols = TABLES[table]
    data = request.get_json(force=True)
    d = db()
    # ملف داخل مجموعة: اشتق القسم من المجموعة تلقائياً
    if table == "products":
        if data.get("group_id"):
            g = d.execute("SELECT cat_id FROM groups WHERE id=?", (data["group_id"],)).fetchone()
            if g:
                data["cat_id"] = g["cat_id"]
        else:
            data["group_id"] = None
    vals = {c: data.get(c) for c in cols}
    if data.get("id"):
        sets = ",".join(f"{c}=?" for c in cols)
        d.execute(f"UPDATE {table} SET {sets} WHERE id=?",
                  [vals[c] for c in cols] + [data["id"]])
        rid = data["id"]
    else:
        ph = ",".join("?" for _ in cols)
        c = d.execute(f"INSERT INTO {table}({','.join(cols)}) VALUES({ph})",
                      [vals[c] for c in cols])
        rid = c.lastrowid
    d.commit()
    return jsonify({"ok": True, "id": rid})

@app.route("/admin/api/<table>/del", methods=["POST"])
@need_admin
def admin_del(table):
    if table not in TABLES: abort(404)
    rid = request.get_json(force=True).get("id")
    db().execute(f"DELETE FROM {table} WHERE id=?", (rid,)); db().commit()
    return jsonify({"ok": True})

@app.route("/admin/api/settings/save", methods=["POST"])
@need_admin
def admin_settings():
    data = request.get_json(force=True)
    d = db()
    for k, v in data.items():
        d.execute("INSERT INTO settings(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=?",
                  (k, str(v), str(v)))
    d.commit()
    return jsonify({"ok": True})

# ---------------------------------------------------------------- templates
# تُحقن القوالب أسفل الملف (كنصوص) لإبقاء كل شيء في ملف واحد.
# ---- استوديو التصميم (محرّك أورنتس) ----
import sqlite3 as _sq
def _pdb():
    c = _sq.connect(DB_PATH); c.row_factory = _sq.Row; return c
def _psettings(con=None):
    c = con or _pdb()
    return {r[0]: r[1] for r in c.execute("SELECT k,v FROM settings")}
def _psave_upload(f, who="admin"):
    if not f or not f.filename: return ""
    os.makedirs(UPLOADS, exist_ok=True)
    name = str(int(time.time())) + "_" + _safe(f.filename)
    f.save(os.path.join(UPLOADS, name))
    return "/files/" + name
import design_suite  # noqa: E402
design_suite.ROOT_DIR = APP_DIR
design_suite.install({
    "app": app, "db": _pdb, "now": lambda: int(time.time()), "jsonify": jsonify, "request": request,
    "settings": _psettings, "require_perm": (lambda _p: need_admin), "audit": (lambda *a, **k: None),
    "save_upload": _psave_upload,
})
from templates_inline import PUBLIC_HTML, ADMIN_HTML, LOGIN_HTML  # noqa: E402

def _warm_all_covers():
    """أول ما يشتغل السيرفر: بيجهّز أغلفة كل الملفات بالخلفية، عشان ولا زائر يستنّى أو يشوف صورة مكسورة."""
    def run():
        time.sleep(10)
        try:
            con = sqlite3.connect(DB_PATH)
            fs = [r[0] for r in con.execute("SELECT file FROM products WHERE active=1 AND COALESCE(image,'')='' AND file LIKE '%.pdf'")]
            con.close()
        except Exception:
            return
        _warm_covers(fs)
    threading.Thread(target=run, daemon=True).start()


_warm_all_covers()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    host = os.environ.get("HOST", "0.0.0.0")
    print(f"توجيهي إنجليزي v{VERSION} → http://{host}:{port}  | الأدمن: /admin")
    app.run(host=host, port=port, debug=False)
