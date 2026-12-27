"""استوديو التصميم (v6.10.0)

- المسودة: كل تعديل بالاستوديو بينحفظ كمسودة (design_draft)، والزبائن ما بيشوفوه.
- المعاينة: الاستوديو بيفتح المتجر جوّا إطار بمفتاح معاينة مؤقت (قراءة بس، ما بينفّذ طلبات)،
  وبيبعتله المسودة لحتى تبيّن فوراً.
- النشر: المسودة بتصير التصميم الحي (design_live + design_css)، وكل نشر بينحفظ كنسخة.
- الرجوع: أي نسخة قديمة بترجع بكبسة، و«التصميم الأصلي» بيرجّع المتجر لشكله الأساسي.

الـ CSS بيولّده static/design.js (نفس المولّد بالمتجر والإدارة)، والسيرفر بيخزّنه لحتى يطلع
من أول لحظة بالصفحة بدون وميض.
"""
import hashlib, hmac, json, os, re

_INSTALLED = False
FONT_PREFIX = 'https://fonts.googleapis.com/css2?family='
HEX = re.compile(r'^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$')
KEEP_VERSIONS = 60


def install(g):
    global _INSTALLED
    if _INSTALLED: return
    _INSTALLED = True
    app = g['app']; db = g['db']; now = g['now']; jsonify = g['jsonify']; request = g['request']
    settings = g['settings']; require_perm = g['require_perm']; audit = g['audit']; save_upload = g['save_upload']
    secret = (os.getenv('SECRET_KEY') or '').encode()

    con = db()
    con.execute('''CREATE TABLE IF NOT EXISTS design_versions(id INTEGER PRIMARY KEY AUTOINCREMENT,data TEXT NOT NULL,css TEXT DEFAULT '',
        fonts TEXT DEFAULT '[]',note TEXT DEFAULT '',kit TEXT DEFAULT '',created_at INTEGER DEFAULT 0,created_by TEXT DEFAULT '')''')
    con.close()

    def set_(con, k, v):
        con.execute('INSERT INTO settings(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v', (k, str(v)))

    def load(s, k):
        try:
            v = json.loads(s.get(k) or 'null')
            return v if isinstance(v, dict) else None
        except Exception:
            return None

    def data_of(raw):
        if not isinstance(raw, dict): raise ValueError('صيغة التصميم غلط')
        txt = json.dumps(raw, ensure_ascii=False)
        if len(txt) > 60000: raise ValueError('التصميم كبير كتير (الـ CSS المخصص طويل؟)')
        return raw, txt

    def css_of(s):
        s = str(s or '')
        if len(s) > 160000: raise ValueError('الـ CSS كبير كتير')
        return s.replace('<', '\\3c ')            # ما في شي بيقدر يسكّر وسم <style>

    def fonts_of(lst):
        out = []
        for u in (lst if isinstance(lst, list) else [])[:3]:
            u = str(u or '')
            if u.startswith(FONT_PREFIX) and re.fullmatch(r'[A-Za-z0-9+:;@&=._%-]+', u[len(FONT_PREFIX):]): out.append(u)
        return out

    # ------------------------------------------------------------------ مفتاح المعاينة (قراءة بس)
    def preview_token(ttl=6 * 3600):
        exp = str(now() + ttl); sig = hmac.new(secret, ('dsprev|' + exp).encode(), hashlib.sha256).hexdigest()[:32]
        return exp + '.' + sig

    def preview_ok(tok):
        try:
            exp, sig = str(tok or '').split('.', 1)
            if int(exp) < now() or not secret: return False
            return hmac.compare_digest(sig, hmac.new(secret, ('dsprev|' + exp).encode(), hashlib.sha256).hexdigest()[:32])
        except Exception:
            return False
    g['ds_preview_ok'] = preview_ok
    g['ds_preview_token'] = preview_token   # v6.16.3: معاينة «📣 زر الانضمام»

    def versions(con, n=40):
        return [dict(r) for r in con.execute('SELECT id,note,kit,created_at,created_by FROM design_versions ORDER BY id DESC LIMIT ?', (n,))]

    # v8.4.2: ترتيب أقسام الرئيسية من أي مكان (الاستوديو، «زر الانضمام ← مكانه») بينحفظ بمكان واحد:
    # التصميم المنشور + المسودة (إذا في) + home_layout. ما بيعمل نسخة جديدة ولا بيغيّر الألوان والأشكال.
    HOME_SECS = ('find', 'stories', 'ticker', 'cats', 'reorder', 'join')   # v8.5.4: find = «🔍 شريط البحث»

    def secs_of(lst):
        out, seen = [], set()
        for x in (lst if isinstance(lst, list) else []):
            if isinstance(x, dict) and x.get('id') in HOME_SECS and x['id'] not in seen:
                seen.add(x['id']); out.append({'id': x['id'], 'on': bool(x.get('on', True))})
        for i, k in enumerate(HOME_SECS):   # الناقص بمكانه بالترتيب الافتراضي
            if k in seen: continue
            j = i - 1
            while j >= 0 and HOME_SECS[j] not in seen: j -= 1
            at = next((n + 1 for n, x in enumerate(out) if x['id'] == HOME_SECS[j]), 0) if j >= 0 else 0
            out.insert(at, {'id': k, 'on': True}); seen.add(k)
        return out

    # ------------------------------------------------------------------ واجهات الإدارة
    @app.get('/api/admin/design')
    @require_perm('settings')
    def admin_design():
        con = db(); s = settings(con)
        out = dict(ok=True, live=load(s, 'design_live'), draft=load(s, 'design_draft'), live_id=int(s.get('design_live_id') or 0),
                   draft_at=int(s.get('design_draft_at') or 0), versions=versions(con), preview_token=preview_token(),
                   logo=s.get('store_logo') or '', store_name=s.get('store_name') or '', skin=s.get('ui_skin') or 'glass',
                   css_missing=not (s.get('design_css') or ''))
        con.close(); return jsonify(out)

    @app.post('/api/admin/design/draft')
    @require_perm('settings')
    def admin_design_draft():
        d = request.get_json(silent=True) or {}
        try:
            if d.get('data') is None: txt = ''
            else: _, txt = data_of(d.get('data'))
        except ValueError as e:
            return jsonify(ok=False, error=str(e)), 400
        con = db(); set_(con, 'design_draft', txt); set_(con, 'design_draft_at', now() if txt else 0); con.close()
        return jsonify(ok=True, saved_at=now())

    @app.post('/api/admin/design/publish')
    @require_perm('settings')
    def admin_design_publish():
        d = request.get_json(silent=True) or {}
        try:
            data, txt = data_of(d.get('data'))
            css = css_of(d.get('css')); fonts = fonts_of(d.get('fonts'))
        except ValueError as e:
            return jsonify(ok=False, error=str(e)), 400
        off = bool(data.get('off'))
        if off: css, fonts = '', []
        note = re.sub(r'\s+', ' ', str(d.get('note') or '')).strip()[:80]
        kit = re.sub(r'[^a-z0-9_-]', '', str(data.get('kit') or '').lower())[:30]
        con = db(); con.execute('BEGIN IMMEDIATE')
        try:
            vid = con.execute('INSERT INTO design_versions(data,css,fonts,note,kit,created_at,created_by) VALUES(?,?,?,?,?,?,?)',
                              (txt, css, json.dumps(fonts), note, kit, now(), str(getattr(request, 'admin_id', '') or ''))).lastrowid
            set_(con, 'design_live', txt); set_(con, 'design_css', css); set_(con, 'design_fonts', json.dumps(fonts))
            set_(con, 'design_live_id', vid); set_(con, 'design_draft', ''); set_(con, 'design_draft_at', 0)
            sl = data.get('sections')                         # v8.4.2: ترتيب الرئيسية بيضل نفسه حتى مع «التصميم الأصلي»
            if isinstance(sl, list) and sl and all(isinstance(x, dict) and x.get('id') in HOME_SECS for x in sl):
                set_(con, 'home_layout', json.dumps(secs_of(sl), ensure_ascii=False))
            if not off:                                       # الأماكن القديمة (لون شريط تيليجرام، الواجهة الكلاسيكية) بتاخد نفس الألوان
                for k, sk in (('brand', 'accent'), ('brand2', 'accent2'), ('bg', 'bg')):
                    if HEX.match(str(data.get(k) or '')): set_(con, sk, data[k])
            old = [r[0] for r in con.execute('SELECT id FROM design_versions ORDER BY id DESC LIMIT -1 OFFSET ?', (KEEP_VERSIONS,))]
            if old: con.execute('DELETE FROM design_versions WHERE id IN (%s)' % ','.join('?' * len(old)), old)
            con.commit()
        except Exception as e:
            try: con.rollback()
            except Exception: pass
            con.close(); return jsonify(ok=False, error='ما زبط النشر: ' + str(e)[:120]), 500
        out = versions(con); con.close()
        audit('design_publish', 'design', vid, {'kit': kit, 'off': off, 'note': note})
        return jsonify(ok=True, id=vid, versions=out, message='تم نشر التصميم ✅ الزبائن بيشوفوه هلق')

    @app.post('/api/admin/design/sections')
    @require_perm('settings')
    def admin_design_sections():
        d = request.get_json(silent=True) or {}
        secs = secs_of(d.get('sections'))
        con = db(); s = settings(con)
        set_(con, 'home_layout', json.dumps(secs, ensure_ascii=False))
        live = load(s, 'design_live')
        if live and not live.get('off'):
            live['sections'] = secs; set_(con, 'design_live', json.dumps(live, ensure_ascii=False))
        dr = load(s, 'design_draft')
        if dr:
            dr['sections'] = secs; set_(con, 'design_draft', json.dumps(dr, ensure_ascii=False))
        con.close()
        audit('home_layout', 'design', 0, {'order': [x['id'] for x in secs if x['on']]})
        return jsonify(ok=True, sections=secs)

    @app.get('/api/admin/design/version/<int:vid>')
    @require_perm('settings')
    def admin_design_version(vid):
        con = db(); r = con.execute('SELECT * FROM design_versions WHERE id=?', (vid,)).fetchone(); con.close()
        if not r: return jsonify(ok=False, error='النسخة مش موجودة'), 404
        try: data = json.loads(r['data'])
        except Exception: data = None
        return jsonify(ok=True, id=vid, data=data, note=r['note'], created_at=r['created_at'])

    @app.post('/api/admin/design/upload')
    @require_perm('settings')
    def admin_design_upload():
        url = save_upload(request.files.get('image'), getattr(request, 'admin_id', 'admin'))
        if not url: return jsonify(ok=False, error='اختار صورة'), 400
        return jsonify(ok=True, url=url)

    # v8.5.0: الـ CSS بيتولّد بالمتصفح (design.js). لما التصميم بينحط من السيرفر («التصميم الأول» تحت)،
    # أول ما الأدمن يفتح اللوحة بيتولّد ويتحفظ هون — لحتى المتجر يطلع بشكله من أول لحظة.
    @app.post('/api/admin/design/css')
    @require_perm('settings')
    def admin_design_css():
        d = request.get_json(silent=True) or {}
        try: css = css_of(d.get('css')); fonts = fonts_of(d.get('fonts'))
        except ValueError as e: return jsonify(ok=False, error=str(e)), 400
        con = db(); s = settings(con); live = load(s, 'design_live')
        if not live or live.get('off') or int(s.get('design_live_id') or 0) != int(d.get('id') or -1) or (s.get('design_css') or ''):
            con.close(); return jsonify(ok=True, skipped=True)
        set_(con, 'design_css', css); set_(con, 'design_fonts', json.dumps(fonts))
        con.execute('UPDATE design_versions SET css=?,fonts=? WHERE id=?', (css, json.dumps(fonts), int(d.get('id') or 0)))
        con.close(); return jsonify(ok=True)

    # v8.5.0: «التصميم الأول» لمتجر جديد أو محدّث (مثلاً الإيمان ستور ← زجاجي): ملف start_design.json جنب البرنامج.
    # بيتطبّق مرة وحدة بس (لكل id)، وبعدها الأدمن بيغيّر براحته. التصميم القديم بيضل بـ«النسخ» إذا بدو يرجعله.
    def start_design():
        try:
            sd = json.load(open(os.path.join(ROOT_DIR, 'start_design.json'), encoding='utf-8'))
            sid, data = str(sd.get('id') or ''), sd.get('design')
            if not sid or not isinstance(data, dict): return
        except Exception:
            return
        con = db()
        try:
            st = settings(con)
            if st.get('start_design_done') == sid: return
            con.execute('BEGIN IMMEDIATE')
            old = load(st, 'design_live')
            if old and not old.get('off') and isinstance(old.get('sections'), list): data = dict(data, sections=old['sections'])
            elif st.get('home_layout'):
                try: data = dict(data, sections=secs_of(json.loads(st['home_layout'])))
                except Exception: pass
            txt = json.dumps(data, ensure_ascii=False)
            kit = re.sub(r'[^a-z0-9_-]', '', str(data.get('kit') or '').lower())[:30]
            vid = con.execute('INSERT INTO design_versions(data,css,fonts,note,kit,created_at,created_by) VALUES(?,?,?,?,?,?,?)',
                              (txt, '', '[]', str(sd.get('note') or 'التصميم الأول')[:80], kit, now(), 'system')).lastrowid
            set_(con, 'design_live', txt); set_(con, 'design_css', ''); set_(con, 'design_fonts', '[]'); set_(con, 'design_live_id', vid)
            set_(con, 'design_draft', ''); set_(con, 'design_draft_at', 0)
            for k, sk in (('brand', 'accent'), ('brand2', 'accent2'), ('bg', 'bg')):
                if HEX.match(str(data.get(k) or '')): set_(con, sk, data[k])
            for k, v in (sd.get('settings') or {}).items():
                if k in ('admin_skin',): set_(con, k, str(v))
            set_(con, 'start_design_done', sid)
            con.commit()
            print(f'🎨 التصميم الأول «{sd.get("note") or sid}» انطبق (القديم بـ«النسخ»)', flush=True)
        except Exception as e:
            try: con.rollback()
            except Exception: pass
            print('start_design:', e, flush=True)
        finally:
            con.close()
    ROOT_DIR = str(g.get('ROOT') or os.path.dirname(os.path.abspath(__file__)))
    start_design()

    # ------------------------------------------------------------------ للصفحة (بدون وميض)
    def page_vars():
        con = db(); s = settings(con); con.close()
        live = load(s, 'design_live')
        on = bool(live) and not live.get('off')
        try: fonts = fonts_of(json.loads(s.get('design_fonts') or '[]'))
        except Exception: fonts = []
        return dict(ds_on=on, ds_css=(s.get('design_css') or '') if on else '', ds_fonts=fonts if on else [])
    g['ds_page_vars'] = page_vars
