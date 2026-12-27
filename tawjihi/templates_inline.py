PUBLIC_HTML = r"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Tawjihi</title>
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#0E4D43">
<link rel="apple-touch-icon" href="/assets/icon-192.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Reem+Kufi:wght@500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --brand:#E9A827; --brand2:#F4C24A; --navy:#1C2A52;
  --bg:#0a1020; --panel:#111a31; --panel2:#18223d; --line:rgba(216,228,255,.09);
  --text:#eaf0ff; --muted:#93a0c4; --onBrand:#122046; --r:20px;
  --fontD:"Reem Kufi","Cairo",system-ui,sans-serif;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0}
body{font-family:"Cairo",system-ui,"Segoe UI",sans-serif;background:var(--bg);color:var(--text);min-height:100vh;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background:
  radial-gradient(680px 460px at 112% -6%,rgba(14,77,67,0.22),transparent 60%),
  radial-gradient(560px 480px at -12% 26%,rgba(11,62,54,0.85),transparent 62%),
  linear-gradient(180deg,#0a1020,#070b16)}
a{color:inherit;text-decoration:none}
.wrap{max-width:720px;margin:0 auto;padding:0 14px 110px}
.svi{width:1.15em;height:1.15em;flex:none;vertical-align:-.18em;display:inline-block}
.svi.flip{transform:scaleX(-1)}

/* ===== شاشة اللودينق على اللوجو ===== */
#splash{position:fixed;inset:0;z-index:90;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;
  background:radial-gradient(60% 60% at 50% 38%,#0d2660,#070b16);
  transition:opacity .45s ease,visibility .45s}
#splash.hide{opacity:0;visibility:hidden}
.splashLogo{position:relative;width:138px;height:138px;border-radius:30px;display:grid;place-items:center;overflow:hidden;
  background:linear-gradient(145deg,var(--brand),var(--brand2));box-shadow:0 24px 60px -18px rgba(14,77,67,0.60);
  animation:logoPulse 1.8s ease-in-out infinite}
.splashLogo.img{background:#fff;padding:12px}
.splashLogo img{width:100%;height:100%;object-fit:contain}
.splashLogo .lt{font-family:var(--fontD);font-weight:800;color:var(--onBrand);font-size:30px;letter-spacing:1px}
.splashLogo::after{content:"";position:absolute;top:0;left:-60%;width:55%;height:100%;z-index:2;
  background:linear-gradient(100deg,transparent,rgba(255,255,255,.5),transparent);transform:skewX(-18deg);animation:shine 1.8s ease-in-out infinite}
.splashRing{width:44px;height:44px;border-radius:50%;border:3px solid rgba(233,168,39,.22);border-top-color:var(--brand);animation:spin .8s linear infinite}
.splashName{font-family:var(--fontD);font-weight:700;color:var(--brand);font-size:22px;letter-spacing:.5px}
@keyframes logoPulse{0%,100%{transform:translateY(0) scale(1)}50%{transform:translateY(-6px) scale(1.04)}}
@keyframes shine{0%{left:-60%}60%,100%{left:120%}}
@keyframes spin{to{transform:rotate(360deg)}}

/* ===== الهيدر ===== */
.top{display:flex;align-items:center;gap:12px;padding:16px 2px 10px}
.logo{width:58px;height:58px;border-radius:16px;flex:none;display:grid;place-items:center;overflow:hidden;
  background:linear-gradient(145deg,var(--brand),var(--brand2));box-shadow:0 12px 26px -12px rgba(14,77,67,0.60)}
.logo.img{background:#fff;padding:5px}
.logo img{width:100%;height:100%;object-fit:contain}
.logo span{font-family:var(--fontD);font-weight:800;color:var(--onBrand);font-size:19px}
.tName{font-family:var(--fontD);font-weight:800;font-size:23px;line-height:1.1;
  background:linear-gradient(95deg,var(--brand),var(--brand2));-webkit-background-clip:text;background-clip:text;color:transparent}
.tTag{color:var(--muted);font-size:12.5px;margin-top:3px}
.admBtn{margin-right:auto;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--panel);border:1px solid var(--line);color:var(--muted)}
.admBtn .svi{width:20px;height:20px}

/* ===== تيكر ===== */
.ticker{margin:8px 0 14px;border:1px solid var(--line);background:linear-gradient(90deg,#3e5589,var(--panel));
  border-radius:14px;overflow:hidden;position:relative;height:42px;display:flex;align-items:center}
.ticker .tk{white-space:nowrap;animation:tick 24s linear infinite;font-weight:600;font-size:13.5px;padding-right:100%;color:#dfe6fb}
@keyframes tick{to{transform:translateX(-100%)}}

/* ===== كاروسيل ===== */
.caro{position:relative;border-radius:var(--r);overflow:hidden;margin-bottom:18px;box-shadow:0 20px 44px -22px rgba(0,0,0,.8)}
.caroTrack{display:flex;transition:transform .5s cubic-bezier(.22,.61,.36,1)}
.slide{min-width:100%;height:190px;position:relative;display:flex;flex-direction:column;justify-content:flex-end;padding:20px;background-size:cover;background-position:center}
.slide .sv{position:absolute;inset:0;background:linear-gradient(125deg,#0E4D43,#1C8C7A)}
.slide.hasImg .sv{background:linear-gradient(180deg,rgba(8,12,24,.12),rgba(8,12,24,.84))}
.slide b,.slide span{position:relative;z-index:1}
.slide b{font-family:var(--fontD);font-size:23px;color:#fff;line-height:1.25}
.slide span{color:rgba(255,255,255,.9);font-size:13.5px;margin-top:4px}
@keyframes slTxt{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
.slide b,.slide span{opacity:0}
.slide.cur b{animation:slTxt .6s .06s both}
.slide.cur span{animation:slTxt .6s .2s both}
@media (prefers-reduced-motion:reduce){.slide b,.slide span{opacity:1}.slide.cur b,.slide.cur span{animation:none}}
.dots{position:absolute;bottom:10px;left:0;right:0;display:flex;gap:6px;justify-content:center;z-index:2}
.dots i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.4);transition:.3s}
.dots i.on{background:var(--brand);width:20px;border-radius:5px}

/* ===== أقسام ===== */
.secHead{display:flex;align-items:center;gap:9px;margin:20px 2px 12px}
.secHead .hi{color:var(--brand)}.secHead .hi .svi{width:22px;height:22px}
.secHead h2{margin:0;font-family:var(--fontD);font-size:19px}
.secHead .cnt{margin-right:auto;font-size:12px;color:var(--brand);background:#e6e8fe;
  border:1px solid rgba(14,77,67,0.32);padding:3px 10px;border-radius:20px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.cat{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:16px;position:relative;overflow:hidden;
  display:flex;flex-direction:column;gap:10px;min-height:120px;cursor:pointer;transition:transform .15s}
.cat:active{transform:scale(.97)}
.cat .ca{width:54px;height:54px;border-radius:15px;display:grid;place-items:center;overflow:hidden;color:var(--brand);
  background:linear-gradient(150deg,#0B3E36,var(--navy));box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 0 0 1px rgba(14,77,67,0.22)}
.cat .ca .svi{width:27px;height:27px}
.cat .ca img{width:100%;height:100%;object-fit:cover;border-radius:15px}
.cat b{font-family:var(--fontD);font-size:16px}
.cat .cp{color:var(--muted);font-size:12px;margin-top:auto}
.cat::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:radial-gradient(70% 60% at 100% 0,rgba(14,77,67,0.14),transparent 60%)}

/* ===== منتجات/ملفات ===== */
.back{display:inline-flex;align-items:center;gap:6px;color:var(--muted);font-weight:600;font-size:14px;margin:4px 2px 2px;cursor:pointer}
.back .svi{width:16px;height:16px}
.prod{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:14px;margin-bottom:12px;display:flex;gap:13px}
.prod .pi{width:76px;height:76px;border-radius:15px;flex:none;display:grid;place-items:center;overflow:hidden;color:var(--brand);
  background:linear-gradient(150deg,#0B3E36,var(--navy));box-shadow:0 0 0 1px rgba(14,77,67,0.20)}
.prod .pi .svi{width:30px;height:30px}
.prod .pi img{width:100%;height:100%;object-fit:cover;border-radius:15px}
.prod .pb{flex:1;min-width:0;display:flex;flex-direction:column}
.prod .pb b{font-family:var(--fontD);font-size:16px}
.prod .pb p{margin:3px 0 0;color:var(--muted);font-size:13px;line-height:1.5}
.prow{display:flex;align-items:center;gap:8px;margin-top:11px;flex-wrap:wrap}
.price{font-weight:800;color:var(--brand);font-size:14.5px}.price:empty{display:none}
.pacts{margin-right:auto;display:flex;gap:8px;flex-wrap:wrap}
.dl,.wa{display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:13px;border:none;border-radius:11px;padding:9px 14px;cursor:pointer}
.dl{background:linear-gradient(145deg,var(--brand),var(--brand2));color:var(--onBrand)}
.dl .svi,.wa .svi{width:16px;height:16px}
.wa{background:#536796;color:#dfe6fb;border:1px solid var(--line)}
.empty{text-align:center;color:var(--muted);padding:50px 20px}
.moreBtn{text-align:center;padding:12px;margin:4px 0 14px;border:1px dashed #a5acf4;border-radius:14px;color:var(--brand);font-weight:800;cursor:pointer}
/* ===== الامتحانات الإلكترونية ===== */
.exGrid{display:grid;gap:10px;margin:4px 0 14px}
.exCard{display:flex;align-items:center;gap:12px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:13px 14px;cursor:pointer;transition:transform .14s,border-color .14s}
.exCard:active{transform:scale(.98)}
.exCard .exIco{width:46px;height:46px;flex:none;border-radius:13px;display:grid;place-items:center;background:linear-gradient(135deg,#d1d5fc,#b7bfd3);color:var(--brand)}
.exCard .exIco .svi{width:24px;height:24px}
.exInfo{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
.exInfo b{font-size:15.5px;color:var(--text)}
.exInfo span{font-size:12px;color:var(--muted)}
.exBest{display:inline-flex;align-items:center;gap:4px;font-size:11px;color:var(--brand);font-weight:800;margin-top:2px}
.exBest .svi{width:13px;height:13px}
.exGo{flex:none;color:var(--muted);transform:scaleX(-1);display:grid;place-items:center}
.exGo .svi{width:20px;height:20px}
.exIntro{text-align:center;background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:26px 20px;margin-top:6px}
.exHero{width:72px;height:72px;margin:0 auto 14px;border-radius:20px;display:grid;place-items:center;background:linear-gradient(135deg,var(--navy),#1C8C7A);color:#fff}
.exHero .svi{width:36px;height:36px}
.exIntro h2{font-family:var(--fontD,inherit);font-size:22px;color:var(--text);margin:0 0 4px}
.exSub{display:inline-block;background:rgba(14,77,67,0.16);color:var(--brand);font-size:12.5px;font-weight:800;padding:4px 12px;border-radius:20px;margin-bottom:8px}
.exDesc{color:var(--muted);font-size:14px;line-height:1.7;margin:6px 0 14px}
.exMetas{display:grid;gap:8px;max-width:280px;margin:0 auto 18px;text-align:right}
.exMeta{display:flex;align-items:center;gap:10px;background:var(--panel2,rgba(255,255,255,.03));border:1px solid var(--line);border-radius:12px;padding:10px 13px;color:var(--text);font-size:13.5px;font-weight:700}
.exMeta .svi{width:19px;height:19px;color:var(--brand);flex:none}
.exChoose{margin:0 0 16px}
.exChLbl{font-size:13.5px;color:var(--text);font-weight:800;margin-bottom:9px}
.exCnts{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.exCnt{background:var(--panel2,rgba(255,255,255,.03));border:1.5px solid var(--line);border-radius:11px;padding:9px 14px;color:var(--text);font-size:13px;font-weight:700;cursor:pointer}
.exCnt.on{border-color:var(--brand);background:rgba(14,77,67,0.16);color:var(--brand)}
.exStart{width:100%;max-width:320px;margin:0 auto;display:flex;align-items:center;justify-content:center;gap:8px;background:linear-gradient(135deg,var(--brand),var(--brand2));color:var(--onBrand);border:none;border-radius:15px;padding:15px;font-size:16px;font-weight:800;cursor:pointer}
.exStart .svi{width:20px;height:20px}
.exRun{padding-bottom:10px}
.exTimer{position:sticky;top:8px;z-index:5;width:max-content;margin:0 auto 12px;display:flex;align-items:center;gap:7px;background:var(--navy);color:#fff;border:1px solid rgba(14,77,67,0.40);border-radius:30px;padding:8px 18px;font-weight:800;font-variant-numeric:tabular-nums}
.exTimer .svi{width:18px;height:18px;color:var(--brand)}
.exTimer.low{background:#7a1020;border-color:#ff5a6a;animation:tkPulse 1s infinite}
@keyframes tkPulse{50%{opacity:.6}}
.exProg{text-align:center;color:var(--muted);font-size:12.5px;font-weight:700;margin-bottom:12px;display:flex;align-items:center;justify-content:center;gap:6px}
.exProg .svi{width:15px;height:15px}
.exQ{background:var(--panel);border:1px solid var(--line);border-radius:17px;padding:16px;margin-bottom:12px}
.exQn{font-size:11.5px;color:var(--brand);font-weight:800;margin-bottom:7px}
.exQt{font-size:16px;color:var(--text);font-weight:700;line-height:1.6;margin-bottom:13px}
.exOpts{display:grid;gap:9px}
.exOpt{text-align:right;background:var(--panel2,rgba(255,255,255,.03));border:1.5px solid var(--line);border-radius:12px;padding:13px 15px;color:var(--text);font-size:14.5px;cursor:pointer;transition:border-color .12s,background .12s;width:100%}
.exOpt:active{transform:scale(.99)}
.exOpt.sel{border-color:var(--brand);background:rgba(14,77,67,0.14);font-weight:800}
.exSubmit{width:100%;display:flex;align-items:center;justify-content:center;gap:8px;background:linear-gradient(135deg,var(--brand),var(--brand2));color:var(--onBrand);border:none;border-radius:15px;padding:16px;font-size:16px;font-weight:800;cursor:pointer;margin-top:6px}
.exSubmit .svi{width:20px;height:20px}
.exResult{text-align:center;background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:24px 20px;margin-top:6px}
.exScore{width:130px;height:130px;margin:0 auto 14px;border-radius:50%;display:grid;place-items:center;align-content:center;position:relative}
.exScore::before{content:'';position:absolute;inset:12px;border-radius:50%;background:var(--panel)}
.exScore .exPct,.exScore span{position:relative;z-index:1}
.exScore.pass{background:#0E4D43 var(--p,100%),rgba(14,77,67,0.16) 0)}
.exScore.fail{background:#e0556a,rgba(224,85,106,.16) 0)}
.exScore .exPct{font-size:34px;font-weight:900;color:var(--text);line-height:1}
.exScore span{font-size:13px;color:var(--muted);font-weight:700;margin-top:3px}
.exVerd{display:flex;align-items:center;justify-content:center;gap:9px;font-size:18px;font-weight:800;margin-bottom:16px}
.exVerd .svi{width:24px;height:24px}
.exVerd.pass{color:var(--brand)}
.exVerd.fail{color:#e0556a}
.exRq{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px;margin-bottom:11px}
.exRqt{display:flex;gap:9px;align-items:flex-start;margin-bottom:10px}
.exRqt b{font-size:14.5px;color:var(--text);line-height:1.6;font-weight:700}
.rOk,.rBad{flex:none;width:24px;height:24px;border-radius:50%;display:grid;place-items:center}
.rOk{background:rgba(14,77,67,0.20);color:var(--brand)}
.rBad{background:rgba(224,85,106,.18);color:#e0556a}
.rOk .svi,.rBad .svi{width:15px;height:15px}
.exRo{display:flex;align-items:center;gap:8px;padding:9px 12px;border-radius:10px;font-size:13.5px;color:var(--muted);border:1px solid transparent}
.exRo i{width:16px;flex:none}
.exRo .svi{width:16px;height:16px;flex:none}
.exRo.ok{background:rgba(14,77,67,0.12);color:var(--text);border-color:rgba(14,77,67,0.35);font-weight:700}
.exRo.ok .svi{color:var(--brand)}
.exRo.bad{background:rgba(224,85,106,.1);color:var(--text);border-color:rgba(224,85,106,.35)}
.exRo.bad .svi{color:#e0556a}
.exExp{display:flex;gap:8px;margin-top:9px;padding:10px 12px;background:rgba(11,62,54,0.22);border-radius:10px;font-size:13px;color:var(--text);line-height:1.6}
.exExp .svi{width:16px;height:16px;color:var(--brand);flex:none;margin-top:2px}
/* الوضع الفاتح للطلاب */
body.light{--bg:#f6f4fa;--panel:#ffffff;--panel2:#f1edf7;--line:rgba(26,18,40,.1);--text:#1a1220;--muted:#6a6180}
body.light::before{background:radial-gradient(680px 460px at 112% -6%,rgba(14,77,67,0.16),transparent 60%),radial-gradient(560px 480px at -12% 26%,rgba(11,62,54,0.12),transparent 62%),linear-gradient(180deg,#f7f5fb,#eee9f4)}
body.light .nav{background:rgba(255,255,255,0.88)}
/* أزرار الهيدر */
.hNames{flex:1;min-width:0}
.hbtn{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--panel);border:1px solid var(--line);color:var(--muted);cursor:pointer;flex:none}
.hbtn .svi{width:19px;height:19px}
#installBtn{color:var(--brand);border-color:rgba(14,77,67,0.40)}
/* عدّاد الامتحان */
.exam{display:flex;align-items:center;gap:13px;background:linear-gradient(135deg,var(--navy),#1C8C7A);border:1px solid rgba(14,77,67,0.35);border-radius:18px;padding:15px 17px;margin:4px 0 12px;color:#fff}
.exam .big{font-family:var(--fontD);font-weight:800;font-size:30px;line-height:1;color:var(--brand2)}
.exam .ed b{font-family:var(--fontD);font-size:15px}
.exam .ed p{margin:2px 0 0;font-size:12px;color:rgba(255,255,255,.8)}
.exam .svi{width:26px;height:26px;color:var(--brand2);margin-right:auto}
/* شارة تم التحميل */
.doneTag{position:absolute;left:4px;top:4px;display:inline-flex;align-items:center;gap:3px;font-size:9px;font-weight:800;color:#fff;background:#16a34a;padding:2px 6px;border-radius:7px}
.doneTag .svi{width:10px;height:10px}
/* تقييم بالنجوم */
.rate{display:flex;align-items:center;gap:2px;margin-top:7px}
.rate .st{cursor:pointer;color:var(--muted);line-height:1}
.rate .st .svi{width:16px;height:16px}
.rate .st.f{color:var(--brand)}.rate .st.f .svi{fill:var(--brand)}
.rate .num{font-size:11.5px;color:var(--muted);margin-right:5px}
/* تبديل العرض + شبكي */
.viewBar{display:flex;justify-content:flex-end;margin:2px 0 8px}
.viewTog{display:flex;gap:4px;background:var(--panel);border:1px solid var(--line);border-radius:11px;padding:3px}
.viewTog button{width:34px;height:30px;border:none;border-radius:8px;background:none;color:var(--muted);cursor:pointer;display:grid;place-items:center}
.viewTog button.on{background:linear-gradient(145deg,var(--brand),var(--brand2));color:var(--onBrand)}
.viewTog button .svi{width:17px;height:17px}
.ggrid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.gcard{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;cursor:pointer;position:relative}
.gcard .gcov{height:150px;background:#0d1426;position:relative;overflow:hidden}
.gcard .gcov img{width:100%;height:100%;object-fit:cover}
.gcard .gcov .svi{position:absolute;inset:0;margin:auto;width:40px;height:40px;color:var(--brand)}
.gcard .gb{padding:9px 11px}
.gcard .gb b{font-family:var(--fontD);font-size:13.5px;display:block;line-height:1.3}
.gcard .gb span{font-size:11px;color:var(--muted)}
/* رسالة ترحيبية */
.welcome{display:flex;align-items:flex-start;gap:9px;background:linear-gradient(135deg,#dcdffd,var(--panel));border:1px solid #bdc1f4;border-radius:16px;padding:13px 15px;margin:4px 0 12px;font-size:13.5px;line-height:1.6}
.welcome .svi{width:19px;height:19px;color:var(--brand);flex:none;margin-top:2px}
/* تواصل */
.contactItem{display:flex;align-items:center;gap:11px;text-decoration:none}
.contactItem .svi{width:20px;height:20px;color:var(--brand);flex:none}
.contactItem b{font-family:var(--fontD);font-size:15px;color:var(--text)}
.contactItem p{margin:2px 0 0;color:var(--muted);font-size:12.5px;direction:ltr;text-align:right}
/* بحث */
.searchBar{display:flex;align-items:center;gap:9px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:0 14px;margin:2px 0 6px}
.searchBar .svi{width:19px;height:19px;color:var(--muted);flex:none}
.searchBar input{flex:1;background:none;border:none;outline:none;color:var(--text);font-family:inherit;font-size:14px;padding:13px 0}
#searchRes{display:none}#searchRes.on{display:block;margin-top:6px}
/* غلاف + شارات + أيقونات الكرت */
.prod .pi.cover{position:relative;background:#0d1426}
.prod .pi.cover img{width:100%;height:100%;object-fit:cover;border-radius:15px}
.hot{position:absolute;right:4px;top:4px;display:inline-flex;align-items:center;gap:3px;font-size:9px;font-weight:800;color:var(--onBrand);background:linear-gradient(145deg,var(--brand),var(--brand2));padding:2px 6px;border-radius:7px}
.hot .svi{width:10px;height:10px}
.pbTop{display:flex;align-items:flex-start;gap:8px}
.pbTop b{flex:1;font-family:var(--fontD);font-size:16px}
.pbIcons{display:flex;gap:4px;flex:none}
.favBtn{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;border:1px solid var(--line);background:var(--panel2);color:var(--muted);cursor:pointer;padding:0}
.favBtn .svi{width:16px;height:16px}
.favBtn.on{color:#f43f5e;border-color:rgba(244,63,94,0.40)}
.favBtn.on .svi{fill:#f43f5e}
.pmeta{display:flex;align-items:center;gap:7px;flex-wrap:wrap;color:var(--muted);font-size:11.5px;margin-top:6px}
.pmeta .svi{width:13px;height:13px;vertical-align:-.15em}
.pmeta .dot{width:3px;height:3px;border-radius:50%;background:var(--muted);opacity:.5}
.toast{position:fixed;bottom:84px;left:50%;transform:translateX(-50%) translateY(30px);background:var(--navy);border:1px solid var(--brand);color:#fff;padding:10px 18px;border-radius:12px;font-weight:600;font-size:13px;opacity:0;transition:.3s;z-index:85;pointer-events:none}
.toast.on{opacity:1;transform:translateX(-50%) translateY(0)}

/* ===== قارئ PDF (تصفّح كتاب) ===== */
.reader{position:fixed;inset:0;z-index:95;display:none;flex-direction:column;background:#070b16}
.reader.on{display:flex}
.rTop{display:flex;align-items:center;gap:10px;padding:12px 14px;border-bottom:1px solid var(--line);background:var(--panel)}
.rTop b{font-family:var(--fontD);font-size:15px;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rIco{width:38px;height:38px;border-radius:11px;display:grid;place-items:center;border:1px solid var(--line);background:var(--panel2);color:var(--text);cursor:pointer}
.rIco.gold{background:linear-gradient(145deg,var(--brand),var(--brand2));color:var(--onBrand);border:none}
.rIco .svi{width:19px;height:19px}
.rStage{flex:1;overflow:auto;display:grid;place-items:center;padding:16px;position:relative;
  background:radial-gradient(70% 70% at 50% 30%,#0d245a,#070b16)}
.rCanvasWrap{position:relative;background:#fff;border-radius:6px;overflow:hidden;box-shadow:0 24px 60px -14px rgba(0,0,0,.75)}
.rCanvasWrap::before{content:"";position:absolute;top:0;bottom:0;left:50%;width:22px;transform:translateX(-50%);z-index:2;pointer-events:none;
  background:linear-gradient(90deg,transparent,rgba(0,0,0,.09),transparent)}
.rCanvasWrap.flip{animation:pageTurn .32s ease}
@keyframes pageTurn{0%{opacity:.3;transform:translateX(14px) scale(.985)}100%{opacity:1;transform:none}}
#rCanvas{display:block;max-width:100%;height:auto}
#book{margin:0 auto}
#book .pg{background:#fff;overflow:hidden}
#book .pg img{width:100%;height:100%;object-fit:contain;display:block;background:#fff}
.stf__parent{box-shadow:0 24px 60px -14px rgba(0,0,0,.75);border-radius:4px}
.rLoad{color:var(--muted);font-size:14px;display:flex;flex-direction:column;align-items:center;gap:14px}
.rLoad .splashRing{width:38px;height:38px}
.rNav{display:flex;align-items:center;gap:12px;justify-content:center;padding:11px;border-top:1px solid var(--line);background:var(--panel)}
.rNav button{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:var(--panel2);color:var(--text);
  border-radius:11px;padding:9px 16px;font-family:inherit;font-weight:700;font-size:13.5px;cursor:pointer}
.rNav button:disabled{opacity:.4}
.rNav button .svi{width:16px;height:16px}
.rPage{min-width:96px;text-align:center;font-size:13px;color:var(--muted);font-weight:600}
.zoomOv{position:fixed;inset:0;z-index:96;display:none;flex-direction:column;background:#070b16}
.zoomOv.on{display:flex}
.zTop{display:flex;align-items:center;gap:10px;padding:12px 14px;border-bottom:1px solid var(--line);background:var(--panel)}
.zCtl{margin-right:auto;display:flex;align-items:center;gap:10px}
.zCtl button{width:40px;height:40px;border-radius:11px;border:1px solid var(--line);background:var(--panel2);color:var(--text);cursor:pointer;display:grid;place-items:center;font-family:inherit}
.zCtl button .svi{width:18px;height:18px}
#zLvl{font-size:13px;color:var(--muted);min-width:44px;text-align:center}
.zStage{flex:1;overflow:auto;background:#fff;-webkit-overflow-scrolling:touch}
.zStage img{display:block;width:100%;height:auto;min-width:100%}

/* ===== مودال الإعلانات ===== */
.modal{position:fixed;inset:0;z-index:80;display:none;align-items:center;justify-content:center;padding:20px;background:rgba(5,8,16,.74);}
.modal.on{display:flex}
.mcard{background:var(--panel);border:1px solid var(--line);border-radius:24px;max-width:430px;width:100%;padding:22px;box-shadow:0 30px 70px -20px rgba(0,0,0,.8);max-height:84vh;overflow:auto}
.mcard h3{font-family:var(--fontD);margin:0 0 4px;font-size:20px;display:flex;align-items:center;gap:8px}
.mcard h3 .svi{width:22px;height:22px;color:var(--brand)}
.annItem{background:var(--panel2);border:1px solid var(--line);border-radius:16px;padding:14px;margin-top:12px;border-right:3px solid var(--brand)}
.annItem b{font-family:var(--fontD);font-size:15.5px;color:var(--brand)}
.annItem p{margin:5px 0 0;color:var(--text);font-size:13.5px;line-height:1.6}
.mok{margin-top:18px;width:100%;background:linear-gradient(145deg,var(--brand),var(--brand2));color:var(--onBrand);border:none;border-radius:14px;padding:14px;font-family:var(--fontD);font-weight:800;font-size:16px;cursor:pointer}

/* ===== شريط سفلي ===== */
.nav{position:fixed;left:0;right:0;bottom:0;z-index:40;background:rgba(255,255,255,0.88);border-top:1px solid var(--line);display:flex;justify-content:space-around;padding:8px 6px 14px}
.nav a{display:flex;flex-direction:column;align-items:center;gap:3px;color:var(--muted);font-size:10.5px;font-weight:600;padding:6px 12px;border-radius:12px;cursor:pointer}
.nav a.on{color:var(--onBrand);background:linear-gradient(145deg,var(--brand),var(--brand2))}
.nav a .svi{width:20px;height:20px}
/* ===== واجهة بفكرة أورنتس: هيدر + زر وسط + قائمة + مطوّر ===== */
.menuBtn{width:46px;height:46px;border-radius:14px;display:grid;place-items:center;background:var(--panel);border:1px solid var(--line);color:var(--text);cursor:pointer;flex:none}
.menuBtn .svi{width:23px;height:23px}
.brandWrap{margin-right:auto;display:flex;align-items:center;gap:11px}
.brandWrap .hNames{text-align:start}
.nav{align-items:flex-end}
.nav a.on{background:none;color:var(--brand)}
.nav .fab{display:flex;flex-direction:column;align-items:center;margin-top:-28px;cursor:pointer;flex:none}
.nav .fab .fb{width:60px;height:60px;border-radius:50%;display:grid;place-items:center;color:var(--onBrand);background:linear-gradient(145deg,var(--brand),var(--brand2));box-shadow:0 12px 26px -8px rgba(14,77,67,0.70),0 0 0 6px var(--bg)}
.nav .fab .fb .svi{width:27px;height:27px}
.nav .fab em{font-style:normal;color:var(--brand);font-size:10.5px;font-weight:800;margin-top:5px}
/* كروت المواد بأغلفة */
.catCover{position:relative;border-radius:var(--r);overflow:hidden;cursor:pointer;display:flex;flex-direction:column;justify-content:flex-end;padding:14px;border:1px solid var(--line)}
.catCover:active{transform:scale(.98)}
.catCover .cov{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.catCover .covBg{position:absolute;inset:0}
.catCover .covIc{position:absolute;top:14px;left:14px;width:46px;height:46px;border-radius:13px;display:grid;place-items:center;background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.2);color:#fff}
.catCover .covIc .svi{width:25px;height:25px}
.catCover::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,12,24,.04) 40%,rgba(8,12,24,.86))}
.catCover b{position:relative;font-family:var(--fontD);font-size:17px;color:#fff}
/* كرت الانضمام */
.joinCard{display:flex;align-items:center;gap:13px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:14px 0 2px;cursor:pointer}
.joinCard .ji{width:46px;height:46px;flex:none;border-radius:13px;display:grid;place-items:center;background:#25D36620;color:#25D366}
.joinCard .ji .svi{width:24px;height:24px}
.joinCard b{font-family:var(--fontD);font-size:15px}.joinCard small{display:block;color:var(--muted);font-size:12px;margin-top:2px}
.joinCard .jgo{margin-right:auto;color:var(--brand)}.joinCard .jgo .svi{width:20px;height:20px}
/* القائمة الجانبية */
.drawer{position:fixed;inset:0;z-index:70;display:none}
.drawer.on{display:block}
.drScrim{position:absolute;inset:0;background:rgba(5,8,15,.6);}
.drPanel{position:absolute;inset-block:0;left:0;width:min(86%,310px);background:linear-gradient(185deg,var(--panel),#0b1324);border-right:1px solid var(--line);display:flex;flex-direction:column;padding:16px 14px;overflow:auto;animation:drIn .25s ease}
@keyframes drIn{from{transform:translateX(30px);opacity:.4}to{transform:none;opacity:1}}
.drX{align-self:flex-start;width:38px;height:38px;border-radius:11px;border:1px solid var(--line);background:var(--panel2);color:var(--muted);display:grid;place-items:center;cursor:pointer}
.drX .svi{width:18px;height:18px}
.drHead{display:flex;align-items:center;gap:11px;margin:8px 2px 16px}
.drLg{width:46px;height:46px;border-radius:13px;overflow:hidden;background:linear-gradient(145deg,var(--brand),var(--brand2));display:grid;place-items:center;color:var(--onBrand);font-family:var(--fontD);font-weight:800}
.drLg.img{background:#fff;padding:4px}.drLg img{width:100%;height:100%;object-fit:contain}
.drHead b{font-family:var(--fontD);font-size:18px;background:linear-gradient(95deg,var(--brand),var(--brand2));-webkit-background-clip:text;background-clip:text;color:transparent;display:block}
.drHead small{display:block;color:var(--muted);font-size:11.5px}
.drL{display:grid;gap:3px}
.drL a{display:flex;align-items:center;gap:12px;padding:12px;border-radius:13px;color:#c3cbe6;font-weight:700;font-size:14.5px;cursor:pointer}
.drL a .svi{width:21px;height:21px;color:var(--muted)}
.drL a.on{background:rgba(14,77,67,0.14);color:var(--brand2)}.drL a.on .svi{color:var(--brand)}
.drTogs{display:grid;gap:3px;margin:8px 0;border-top:1px solid var(--line);padding-top:8px}
.drTog{display:flex;align-items:center;gap:12px;padding:11px;border-radius:12px;color:#c3cbe6;font-weight:700;font-size:14px;cursor:pointer;background:none;border:0;width:100%;text-align:start;font-family:inherit}
.drTog .svi{width:20px;height:20px;color:var(--muted)}
.devFt{border-top:1px solid var(--line);padding-top:12px;margin-top:auto}
.devLbl{display:block;color:var(--muted);font-size:11px;margin:0 4px 7px;font-weight:700}
.devCard{display:flex;align-items:center;gap:11px;width:100%;background:linear-gradient(135deg,#e0e3fa,var(--panel2));border:1px solid #c0c4f4;border-radius:15px;padding:11px 12px;cursor:pointer;text-align:start;font-family:inherit}
.devCard .dl{width:42px;height:42px;flex:none;border-radius:12px;overflow:hidden;background:linear-gradient(145deg,var(--brand),var(--brand2));display:grid;place-items:center;color:var(--onBrand);font-family:var(--fontD);font-weight:800;font-size:18px}
.devCard .dl img{width:100%;height:100%;object-fit:cover}
.devCard .dt{flex:1;min-width:0}
.devCard .dt b{font-family:var(--fontD);font-size:15px;display:block;color:var(--text)}
.devCard .dt i{font-style:normal;color:var(--brand);font-size:11px;letter-spacing:1px}
.devCard .dt small{display:block;color:var(--muted);font-size:11px;margin-top:1px}
.devCard .dg{color:var(--brand)}.devCard .dg .svi{width:18px;height:18px}
/* نافذة عن المطوّر */
.devSheetOv{position:fixed;inset:0;z-index:80;display:none;align-items:flex-end;justify-content:center;background:rgba(5,8,15,.68);}
.devSheetOv.on{display:flex}
.devSheet{width:min(100%,560px);max-height:92vh;overflow:auto;background:linear-gradient(185deg,var(--panel),#0b1324);border:1px solid var(--line);border-radius:24px 24px 0 0;padding:22px 18px 26px;animation:drIn .3s ease}
.devTop{text-align:center;margin-bottom:16px;position:relative}
.devShX{position:absolute;top:-6px;right:-4px;width:36px;height:36px;border-radius:11px;border:1px solid var(--line);background:var(--panel2);color:var(--muted);display:grid;place-items:center;cursor:pointer}
.devShX .svi{width:17px;height:17px}
.devTop .big{width:72px;height:72px;margin:0 auto 12px;border-radius:20px;overflow:hidden;background:linear-gradient(145deg,var(--brand),var(--brand2));display:grid;place-items:center;color:var(--onBrand);font-family:var(--fontD);font-weight:800;font-size:30px;box-shadow:0 16px 36px -14px rgba(14,77,67,0.60)}
.devTop .big img{width:100%;height:100%;object-fit:cover}
.devTop b{font-family:var(--fontD);font-size:23px;display:block}
.devTop i{font-style:normal;color:var(--brand);letter-spacing:2px;font-size:13px}
.devTop span{display:block;color:var(--muted);font-size:12.5px;margin-top:5px}
.d3lbl{display:flex;align-items:center;justify-content:center;gap:7px;color:var(--brand);font-weight:800;font-size:13px;margin:4px 0 12px}
.d3lbl .svi{width:17px;height:17px}
.shots{display:flex;gap:10px;overflow-x:auto;padding:2px 2px 6px;justify-content:flex-start}
.shot{width:84px;height:150px;border-radius:14px;flex:none;position:relative;overflow:hidden;border:1px solid var(--line)}
.shot img{width:100%;height:100%;object-fit:cover}
.shot .sh{position:absolute;top:0;left:0;right:0;height:24px;display:flex;align-items:center;padding:0 8px}
.shot .sh i{width:7px;height:7px;border-radius:50%}
.shot .bn{position:absolute;top:32px;left:8px;right:8px;height:38px;border-radius:8px}
.shot .gr{position:absolute;bottom:10px;left:8px;right:8px;display:grid;grid-template-columns:1fr 1fr;gap:5px}
.shot .gr i{height:24px;border-radius:5px;background:rgba(255,255,255,.14)}
.feats{display:grid;gap:9px;margin:16px 0}
.feat{display:flex;align-items:center;gap:11px;background:var(--panel2);border:1px solid var(--line);border-radius:14px;padding:11px 13px}
.feat .fi{width:38px;height:38px;flex:none;border-radius:11px;background:#e3e5fd;color:var(--brand);display:grid;place-items:center}
.feat .fi .svi{width:19px;height:19px}
.feat b{font-size:13.5px}.feat small{display:block;color:var(--muted);font-size:11.5px;margin-top:1px}
.devActs{display:grid;gap:9px}
.devBtn{display:flex;align-items:center;justify-content:center;gap:9px;padding:13px;border-radius:14px;font-weight:800;font-size:14px;border:0;cursor:pointer;font-family:inherit;text-decoration:none}
.devBtn.wa{background:#25D366;color:#042a14}.devBtn.tg{background:#229ED9;color:#fff}
.devBtn .svi{width:19px;height:19px}
.devSig{text-align:center;color:var(--muted);font-size:11.5px;margin-top:16px;display:flex;flex-direction:column;gap:2px}
.devSig b{color:var(--brand);font-family:var(--fontD);font-size:14px}
html.ds{--panel:var(--surface);--panel2:var(--surface2);--shadow:var(--sh2);--navy:var(--brand)}
/* ===== StudyHub-style light · دارك اختياري ===== */
:root{
  --bg:#EEF3FF; --panel:#FFFFFF; --panel2:#F5F8FF; --line:#E3EAFB;
  --text:#0E1B3D; --muted:#6B7A99;
  --brand:#0E4D43; --brand2:#1C8C7A; --navy:#0E2A6B; --onBrand:#FFFFFF;
  --violet:#0E4D43; --ok:#16A34A; --bad:#DC2626;
  --shadow:0 10px 30px -14px rgba(37,99,235,.28),0 2px 6px rgba(14,27,61,.05);
  --r:22px; --fontD:"Cairo",system-ui,sans-serif;
}
html:not(.ds) body.dark{
  --bg:#0A1020; --panel:#121B33; --panel2:#18223F; --line:#1F2B4D;
  --text:#EAF0FF; --muted:#93A0C4; --brand:#2FB39A; --brand2:#6AA2FF; --navy:#0B1A3F;
  --shadow:0 12px 34px -16px rgba(0,0,0,.6);
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{background:var(--bg)}
body{font-family:"Cairo",system-ui,"Segoe UI",sans-serif;background:var(--bg);color:var(--text);min-height:100vh;overflow-x:hidden;margin:0}
body::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;
  background:radial-gradient(520px 380px at 100% -4%,rgba(79,139,255,.28),transparent 62%),
             radial-gradient(420px 340px at -8% 18%,rgba(14,77,67,.10),transparent 60%)}
html:not(.ds) body.dark::before{background:radial-gradient(520px 380px at 100% -4%,rgba(76,141,255,.18),transparent 62%)}
button{font-family:inherit}
.svi{width:22px;height:22px;flex:none;display:inline-block;vertical-align:middle}
.wrap{max-width:560px;margin:0 auto;padding:14px 16px 118px}
#splash{position:fixed;inset:0;z-index:300;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;transition:opacity .35s,visibility .35s}
#splash.hide{opacity:0;visibility:hidden}
.splashLogo{width:86px;height:86px;border-radius:26px;display:grid;place-items:center;background:linear-gradient(145deg,var(--brand),var(--brand2));box-shadow:0 22px 50px -18px rgba(37,99,235,.6);overflow:hidden}
.splashLogo img{width:100%;height:100%;object-fit:cover}
.splashLogo .lt{font-weight:900;color:#fff;font-size:30px}
.splashLogo .svi{width:40px;height:40px;color:#fff}
.splashName{font-weight:900;color:var(--text);font-size:22px}
.splashRing{width:40px;height:40px;border-radius:50%;border:3px solid rgba(37,99,235,.18);border-top-color:var(--brand);animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes tkPulse{50%{opacity:.6}}

/* الرأس */
.top{display:flex;align-items:center;gap:12px;padding:6px 2px 4px}
.menuBtn{width:46px;height:46px;border-radius:50%;border:none;background:var(--panel);color:var(--text);display:grid;place-items:center;box-shadow:var(--shadow);cursor:pointer;flex:none}
.menuBtn .svi{width:22px;height:22px}
.brandWrap{flex:1;min-width:0;display:flex;align-items:center;justify-content:flex-end;gap:10px}
.hNames{min-width:0;text-align:end}
.brandWrap .hNames{text-align:end}
.tName{font-weight:900;font-size:21px;line-height:1.15;color:var(--text);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tTag{font-size:12px;color:var(--muted);font-weight:600;margin-top:2px}
.logo{width:46px;height:46px;border-radius:15px;display:grid;place-items:center;background:linear-gradient(145deg,var(--brand),var(--brand2));color:#fff;flex:none;overflow:hidden;box-shadow:0 10px 22px -10px rgba(37,99,235,.7)}
.logo img{width:100%;height:100%;object-fit:cover}
.logo span{font-weight:900;color:#fff;font-size:18px}
.logo .svi{width:24px;height:24px;color:#fff}
.ticker{margin:10px 0 14px;background:var(--panel);border-radius:14px;padding:9px 14px;box-shadow:var(--shadow);overflow:hidden;font-size:13px;color:var(--muted);font-weight:600;white-space:nowrap}
.tk{display:inline-block;animation:tkPulse 3s ease-in-out infinite}

/* كاروسيل - بانر */
.caro{position:relative;border-radius:var(--r);overflow:hidden;box-shadow:var(--shadow);margin-bottom:16px;background:linear-gradient(145deg,var(--brand),#1E40AF)}
.caroTrack{display:flex;transition:transform .55s cubic-bezier(.2,.8,.2,1)}
.slide{position:relative;flex:0 0 100%;min-height:172px;padding:24px 22px;display:flex;flex-direction:column;justify-content:flex-end;overflow:hidden;color:#fff;background-size:cover;background-position:center}
.slide .sv{position:absolute;inset:0;background:linear-gradient(120deg,rgba(11,62,54,.25),rgba(11,62,54,.78))}
.slide.hasImg .sv{background:linear-gradient(120deg,rgba(11,62,54,.1),rgba(11,62,54,.8))}
.slide b,.slide span{position:relative}
.slide b{font-weight:900;font-size:22px;line-height:1.3}
.slide span{font-size:13.5px;opacity:.92;margin-top:4px}
.dots{position:absolute;bottom:10px;right:0;left:0;display:flex;justify-content:center;gap:6px}
.dots i{width:7px;height:7px;border-radius:4px;background:rgba(255,255,255,.5);transition:.3s}
.dots i.on{background:#fff;width:20px}

/* بحث */
.searchBar{display:flex;align-items:center;gap:10px;background:var(--panel);border-radius:999px;padding:0 18px;margin:0 0 14px;box-shadow:var(--shadow)}
.searchBar .svi{width:20px;height:20px;color:var(--brand)}
.searchBar input{flex:1;background:none;border:none;outline:none;color:var(--text);font-family:inherit;font-size:14.5px;padding:14px 0}
.searchBar input::placeholder{color:var(--muted)}
#searchRes{display:none}#searchRes.on{display:block;margin-bottom:12px}


.dev{margin:28px 0 10px;display:grid;justify-items:center;gap:10px}
.devLbl{display:flex;align-items:center;gap:10px;font-size:11.5px;font-weight:700;color:var(--muted);letter-spacing:.4px}
.devLbl:before,.devLbl:after{content:"";width:34px;height:1px;background:linear-gradient(90deg,transparent,currentColor)}
.devLbl:after{transform:scaleX(-1)}
/* v9.9.1: بطاقة المطوّر فخمة غامقة بذهبي */
.devCard{position:relative;isolation:isolate;overflow:hidden;display:flex;align-items:center;gap:13px;width:min(344px,100%);padding:15px 15px 15px 17px;border-radius:23px;text-align:start;color:#f4ecd8;
  background:radial-gradient(120% 150% at 100% 0%,rgba(216,180,94,.20),transparent 55%),radial-gradient(110% 130% at 0% 100%,rgba(216,180,94,.10),transparent 60%),linear-gradient(145deg,#17171d,#211c14 58%,#120f0a);
  box-shadow:0 20px 44px -20px rgba(0,0,0,.65),0 0 44px -14px rgba(216,180,94,.32),inset 0 1px 0 rgba(255,255,255,.07);transition:transform .2s cubic-bezier(.2,.8,.2,1)}
:root[data-theme=dark] .devCard{background:radial-gradient(120% 150% at 100% 0%,rgba(216,180,94,.22),transparent 55%),radial-gradient(110% 130% at 0% 100%,rgba(216,180,94,.12),transparent 60%),linear-gradient(145deg,#181820,#241e15 58%,#130f09)}
.devCard:active{transform:scale(.97)}
.devCard:before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;padding:1.5px;
  background:#0E4D43,#e6c181,#f6dc92 22%,rgba(216,180,94,.22) 50%,#f6dc92 78%,#e6c181);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:devSpin 7s linear infinite}
.devCard:after{content:"";position:absolute;z-index:-1;top:0;bottom:0;width:38%;left:-60%;background:linear-gradient(100deg,transparent,rgba(246,220,146,.3),transparent);transform:skewX(-18deg);animation:devSweep 6s ease-in-out infinite}
@keyframes devSpin{to{--devA:360deg}}
@keyframes devSweep{0%,62%{left:-60%}100%{left:130%}}
.sheetW:has(.devSheet){background:rgba(15,30,60,.18);}
.sheet.devSheet{color:#0f172a;border-top:1px solid rgba(255,255,255,.95);padding-bottom:calc(16px + env(safe-area-inset-bottom));
  background:radial-gradient(70% 36% at 50% 4%,rgba(79,168,255,.20),transparent 70%),radial-gradient(60% 30% at 8% 100%,rgba(233,190,110,.22),transparent 70%),radial-gradient(45% 28% at 100% 60%,rgba(124,192,255,.14),transparent 70%),rgba(250,252,255,.86);
box-shadow:0 -20px 50px -20px rgba(30,80,160,.35)}
.devSheet .grab{background:rgba(15,23,42,.14)}
.devX{position:absolute;top:14px;left:14px;z-index:2;background:rgba(255,255,255,.75);border:1px solid rgba(15,23,42,.08);color:#0f172a;box-shadow:0 4px 12px -6px rgba(15,23,42,.25)}
.devIco{display:block;flex:none;border-radius:26%;background:#000 url('/static/dev_icon.webp') center/cover;box-shadow:0 0 0 2px #fff,0 0 0 3.5px rgba(214,170,98,.55),0 16px 32px -12px rgba(30,100,220,.55)}
.devIco.lg{width:96px;height:96px}
.devIco.md{width:66px;height:66px}
.devWm{font-style:normal;direction:ltr;font-size:11px;font-weight:700;letter-spacing:6px;padding-left:6px;background:linear-gradient(90deg,#a8711f,#dcae58 55%,#a8711f);-webkit-background-clip:text;background-clip:text;color:transparent}
.devActs{display:grid;gap:10px;margin-top:16px}
.devBtn{height:54px;border-radius:17px;display:flex;align-items:center;justify-content:center;gap:9px;font-weight:700;font-size:15.5px;color:#fff;transition:transform .15s}
.devBtn:active{transform:scale(.97)}
.devBtn svg{width:22px;height:22px}
.devBtn.wa{background:linear-gradient(135deg,#25d366,#128c7e);box-shadow:0 14px 28px -14px rgba(18,140,126,.85)}
.devBtn.tg{background:rgba(255,255,255,.7);border:1px solid rgba(42,171,238,.4);color:#1f8fd0}
.devSig{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:18px;font-size:11px;color:#94a3b8}
.devSig b{direction:ltr;letter-spacing:3px;font-weight:700;background:linear-gradient(90deg,#a8711f,#dcae58,#a8711f);-webkit-background-clip:text;background-clip:text;color:transparent}
.devSig:before,.devSig:after{content:"";flex:1;max-width:56px;height:1px;background:linear-gradient(90deg,transparent,rgba(15,23,42,.18))}
.devSig:after{transform:scaleX(-1)}
.v1Top{display:grid;justify-items:center;gap:5px;text-align:center;padding:10px 0 0}
.v1Top .devIco{margin-bottom:12px;animation:devIn .5s cubic-bezier(.2,.8,.2,1) both}
@keyframes devIn{from{opacity:0;transform:scale(.9)}}
.devNm{font-size:25px;font-weight:700;line-height:1.2}
.devRole{font-size:13px;color:#64748b;margin-top:2px}
/* v9.9: كاروسيل عرض 3D بصفحة المطوّر */
.d3lbl{display:flex;align-items:center;justify-content:center;gap:7px;margin:18px 0 2px;font-size:13.5px;font-weight:800;color:#64748b}
.d3lbl svg.i{width:17px;height:17px;color:#d8b45e}
.d3wrap{perspective:1300px;perspective-origin:50% 45%;height:392px;margin:2px 0 6px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 16%,#000 84%,transparent);mask-image:linear-gradient(90deg,transparent,#000 16%,#000 84%,transparent)}
.d3stage{position:relative;width:154px;height:346px;margin:12px auto 0;transform-style:preserve-3d;animation:d3spin 26s linear infinite;will-change:transform}
.d3wrap.paused .d3stage{animation-play-state:paused}
@keyframes d3spin{to{transform:rotateY(-360deg)}}
.d3c{position:absolute;inset:0;border-radius:22px;overflow:hidden;backface-visibility:hidden;box-shadow:0 26px 46px -22px rgba(10,20,40,.65);border:1px solid rgba(255,255,255,.14)}
.d3s{position:absolute;inset:0;display:flex;flex-direction:column;gap:7px;padding:11px}
.d3hd{display:flex;align-items:center;gap:7px}
.d3hd i{width:22px;height:22px;border-radius:50%;flex:none;box-shadow:0 2px 8px rgba(0,0,0,.45)}
.d3hd b{flex:1;height:9px;border-radius:5px;background:rgba(255,255,255,.32)}
.d3bn{height:58px;border-radius:12px;border:1px solid rgba(255,255,255,.16)}
.d3g{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:7px}
.d3g i{border-radius:9px;background:rgba(255,255,255,.17);border:1px solid rgba(255,255,255,.1)}
.d3img{width:100%;height:100%;object-fit:contain;object-position:center;display:block;background:#15151a}
@media (prefers-reduced-motion:reduce){.d3stage{animation:none;transform:rotateY(-12deg)}}
.devList{margin-top:18px;border-radius:22px;padding:2px 14px;background:rgba(255,255,255,.66);border:1px solid rgba(15,23,42,.06);box-shadow:0 14px 34px -22px rgba(15,23,42,.35)}
.devList>div{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid rgba(15,23,42,.06)}
.devList>div:last-child{border-bottom:0}
.devList .dI{width:42px;height:42px;flex:none;border-radius:13px;display:grid;place-items:center;color:#2b6fd6;background:linear-gradient(140deg,rgba(79,168,255,.16),rgba(214,170,98,.18))}
.devList .dI svg{width:21px;height:21px}
.devList p{margin:0;display:grid;line-height:1.4}
.devList b{font-size:14.5px;font-weight:700}
.devList small{font-size:12px;color:#64748b}
.nxDrFt .dev{margin:0 0 6px}
.nxDrFt .devCard{width:100%}

/* ===== توقيع المطوّر — منقول من تصميم أورنتس ===== */
.devMono{background:linear-gradient(145deg,#0E4D43,#1C8C7A);color:#fff;display:grid;place-items:center;font-weight:900;font-size:28px}
.devIco.md{font-size:24px}
.devCard .dtx{flex:1;min-width:0;display:grid;gap:2px}
.devCard .dtx b{font-size:15px;font-weight:800}
.devCard .dtx small{color:var(--muted);font-size:11.5px}
.devCard .dgo{color:var(--brand);transform:scaleX(-1);display:grid;place-items:center}
.devSheetOv .devSheet{background:var(--panel);color:var(--text);max-height:92vh;border-radius:28px 28px 0 0;padding-bottom:calc(16px + env(safe-area-inset-bottom));display:block}
.devSheet .devList{background:var(--panel2);border-color:var(--line)}
.devSheet .devList b{color:var(--text)}
.devSheet .devRole{color:var(--muted)}
.devSheet .d3lbl{color:var(--text)}
.devSheet .d3lbl .svi{color:var(--brand)}
.devSheet .devSig{color:var(--muted)}
.devSheet .devBtn.tg{background:var(--panel2);color:#1f8fd0}
.devSheet .dI{background:rgba(37,99,235,.10);color:var(--brand)}
.devSheet .devNm{color:var(--text)}
.devSheet .d3img{background:#15151a}
.devSheet .d3c{border-radius:14px}
.devSheet .d3stage{width:120px;height:250px}
.devSheet .d3wrap{height:300px}
.devSheet .devBtn{height:50px}
.devSheet .devActs{margin-top:14px}
/* ===== شاشات الامتحان — ستايل الكويز البنفسجي ===== */
.qHero{text-align:center;background:linear-gradient(180deg,#F3E8FF 0%,#D8B4FE 60%,#C4A5F5 100%);border-radius:28px;padding:30px 20px 26px;margin-top:6px;box-shadow:0 22px 44px -22px rgba(14,77,67,.55);color:#3B1A6B}
.qLogo{width:104px;height:104px;margin:4px auto 14px;border-radius:30px;overflow:hidden;display:grid;place-items:center;background:#fff;box-shadow:0 14px 30px -14px rgba(14,77,67,.6)}
.qLogo img{width:82%;height:82%;object-fit:contain}
.qLogo .lt{color:#0E4D43;font-size:26px}
.qTitle{font-size:24px;font-weight:900;color:#3B1A6B;margin:6px 0 2px;letter-spacing:.5px}
.qSub{display:inline-block;background:rgba(14,77,67,.18);color:#5B21B6;font-weight:800;font-size:12.5px;padding:4px 12px;border-radius:999px;margin:4px 0 6px}
.qDesc{margin:6px 0 10px;font-size:13px;color:#5B3B8A;line-height:1.6}
.qHero .exMetas{background:rgba(255,255,255,.55);border-radius:18px;padding:10px;margin:12px auto 14px;max-width:300px;text-align:start}
.qHero .exMeta{background:transparent;border:none;color:#3B1A6B;padding:6px 8px}
.qHero .exMeta .svi{color:#0E4D43}
.qHero .exChLbl{color:#3B1A6B}
.qStart{display:block;width:70%;max-width:240px;margin:8px auto 0;border:none;border-radius:999px;padding:14px 20px;background:linear-gradient(145deg,#2FB39A,#0E4D43);color:#fff;font-weight:900;font-size:18px;letter-spacing:2px;cursor:pointer;box-shadow:0 14px 26px -10px rgba(14,77,67,.8)}
.qRun{padding:4px 0 24px}
.qRun .exProg{color:#0B3E36}
.qRun .exTimer{color:#0B3E36}
.exQ.exQ{background:transparent;border:none;box-shadow:none;padding:0;margin-bottom:22px;text-align:center}
.qNum{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:50%;background:#2FB39A;color:#fff;font-weight:900;font-size:17px;margin:0 auto -20px;position:relative;z-index:1;box-shadow:0 8px 18px -8px rgba(14,77,67,.8)}
.qBub{background:linear-gradient(160deg,#F5EEFF,#E4CCFF);border-radius:26px 26px 26px 26px;padding:30px 22px 22px;box-shadow:0 14px 30px -18px rgba(14,77,67,.6);margin:0 auto 18px;max-width:330px}
.qBub .exQt{margin:0;font-size:17px;font-weight:800;color:#3B1A6B;line-height:1.6}
.qRun .exOpts{display:grid;gap:11px;max-width:330px;margin:0 auto}
.qRun .exOpt{background:linear-gradient(90deg,#D9C2FF,#E8D9FF);border:2px solid transparent;border-radius:999px;padding:9px 14px 9px 10px;color:#3B1A6B;font-weight:700;font-size:15px;box-shadow:0 8px 16px -12px rgba(14,77,67,.6);justify-content:flex-start;gap:12px}
.qRun .exOpt .ol{width:30px;height:30px;background:#fff;color:#0E4D43;font-weight:900;font-size:14px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(14,77,67,.2)}
.qRun .exOpt .ot{flex:1;text-align:start}
.qRun .exOpt.sel{background:linear-gradient(90deg,#2FB39A,#0E4D43);color:#fff;border-color:#0B3E36}
.qRun .exOpt.sel .ol{background:#fff;color:#0E4D43}
.qRun .exSubmit{max-width:330px;margin:20px auto 0}
/* تفاصيل إضافية للمكوّنات الموروثة */
.catCover::before,.catCover::after{display:none}
.catCover{overflow:visible;border:none}
.annItem{background:var(--panel2);border:1px solid var(--line);border-radius:16px;padding:12px 14px;margin-top:10px;border-right:none}
.annItem b{font-family:var(--fontD);font-size:15px;color:var(--brand)}
.annItem p{margin:5px 0 0;color:var(--text);font-size:13.5px;line-height:1.6}
.mcard{background:var(--panel);border:none;box-shadow:0 30px 60px -20px rgba(14,27,61,.4)}
.mok{font-family:"Cairo",sans-serif;font-weight:900;font-size:15px;border-radius:999px;padding:14px;box-shadow:0 14px 26px -12px rgba(37,99,235,.7)}
.cat::after{display:none}
.nav{background:var(--panel)}
body.light .nav{background:var(--panel)}
.catCover .covIc,.catCover .cov{position:static;inset:auto}
.catCover .cgo{display:none}
.catCover .covIc{width:58px;height:58px;background:rgba(37,99,235,.10);color:var(--brand);border:none}
.catCover .covIc .svi{width:26px;height:26px}
.catCover .cov{width:58px;height:58px;border-radius:50%;overflow:hidden;display:block;flex:none}
.catCover .cov img{width:100%;height:100%;object-fit:cover;display:block}
.ticker .tk{color:var(--brand)!important;font-size:13px}
.ticker{background:var(--panel)!important;border:none!important}
.catCover b{position:static;color:var(--text);font-family:"Cairo",sans-serif}
.nav{inset:auto;left:50%;right:auto;top:auto;bottom:12px;border:none;padding:0 6px;}
.nav a.on{color:var(--brand)}
/* ترحيب */
.greet{margin:2px 2px 12px}
.greet b{display:block;font-size:22px;font-weight:900;color:var(--text)}
.greet span{font-size:13px;color:var(--muted);font-weight:600}
/* عناوين الأقسام */
.secHead{display:flex;align-items:center;gap:8px;margin:20px 2px 12px}
.secHead .hi{color:var(--brand);display:inline-flex}
.secHead .hi .svi{width:20px;height:20px}
.secHead h2{margin:0;font-size:18px;font-weight:900;color:var(--text)}
.secHead .cnt{margin-right:auto;font-size:12px;color:var(--brand);font-weight:800;background:rgba(37,99,235,.10);padding:4px 10px;border-radius:999px}

/* شبكة المواد — كروت بيضاء مع دائرة لونية */
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.catCover{position:relative;background:var(--panel);border-radius:20px;padding:14px 10px 12px;box-shadow:var(--shadow);cursor:pointer;display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;transition:transform .15s}
.catCover:active{transform:scale(.97)}
.catCover .covBg{display:none}
.covIc,.cov{width:58px;height:58px;border-radius:50%;display:grid;place-items:center;overflow:hidden;color:var(--brand);background:rgba(37,99,235,.10)}
.cov{object-fit:cover;background:none}
.covIc .svi{width:26px;height:26px}
.catCover b{font-size:14px;font-weight:800;color:var(--text);line-height:1.3}
.catCover .cc{font-size:11.5px;color:var(--muted);font-weight:600}
.catCover .cgo{position:absolute;left:8px;top:8px;width:24px;height:24px;border-radius:50%;background:var(--panel2);color:var(--brand);display:grid;place-items:center}
.catCover .cgo .svi{width:14px;height:14px}
.cat{position:relative;background:var(--panel);border-radius:20px;padding:14px 10px;box-shadow:var(--shadow);cursor:pointer}
.cat .ca{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;overflow:hidden;color:var(--brand);background:rgba(37,99,235,.10)}
.cat .ca img{width:100%;height:100%;object-fit:cover}
.cat b{font-size:14px;font-weight:800}
.cp{font-size:11.5px;color:var(--muted)}
.empty{text-align:center;color:var(--muted);font-size:13.5px;padding:26px 14px;background:var(--panel);border-radius:18px;box-shadow:var(--shadow)}

/* كرت الانضمام واتساب */
.joinCard{display:flex;align-items:center;gap:12px;background:var(--panel);border-radius:20px;padding:12px 14px;margin-bottom:14px;box-shadow:var(--shadow);cursor:pointer}
.joinCard b{display:block;font-size:14.5px;font-weight:800}
.joinCard small{color:var(--muted);font-size:12px}
.joinCard .ji{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:#25D366;color:#fff;flex:none}
.joinCard .ji .svi{width:22px;height:22px}
.joinCard>div{flex:1;min-width:0}
.jgo{color:var(--muted);transform:scaleX(-1);display:grid;place-items:center}

/* بطاقة الامتحان (بنفسجي من تصميم الكويز) */
.exam{display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,#3FBFA6,#0E4D43);color:#fff;border-radius:22px;padding:16px 18px;margin-bottom:14px;box-shadow:0 16px 34px -16px rgba(14,77,67,.7)}
.exam .big{font-size:34px;font-weight:900;line-height:1;min-width:58px;text-align:center;background:rgba(255,255,255,.2);border-radius:16px;padding:10px 6px}
.exam .ed{flex:1}
.exam b{font-size:16px;font-weight:900;display:block}
.exam p{margin:3px 0 0;font-size:12.5px;opacity:.92}
.exam .svi{width:30px;height:30px;opacity:.9}

/* امتحانات */
.exGrid{display:grid;grid-template-columns:1fr;gap:12px}
.exIntro{text-align:center;background:var(--panel);border-radius:24px;padding:26px 20px;margin-top:6px;box-shadow:var(--shadow)}
.exHero{width:76px;height:76px;margin:0 auto 14px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#9FE0CE,#0E4D43);color:#fff}
.exHero .svi{width:36px;height:36px}
.exIntro h2{font-size:21px;color:var(--text);margin:0 0 4px;font-weight:900}
.exSub{display:inline-block;background:rgba(14,77,67,.12);color:var(--violet);font-size:12.5px;font-weight:800;padding:4px 12px;border-radius:999px;margin-bottom:8px}
.exCard{background:var(--panel);border-radius:20px;padding:14px;box-shadow:var(--shadow);display:flex;align-items:center;gap:12px;cursor:pointer}
.exCard .exIco{width:48px;height:48px;border-radius:14px;background:rgba(14,77,67,.12);color:var(--violet);display:grid;place-items:center;flex:none}
.exInfo{flex:1;min-width:0}
.exInfo b{display:block;font-size:14.5px;font-weight:800}
.exMeta{font-size:12px;color:var(--muted)}
.exGo{color:var(--muted);transform:scaleX(-1);display:grid;place-items:center}
.exGo .svi{width:20px;height:20px}
.exProg{text-align:center;color:var(--muted);font-size:12.5px;font-weight:700;margin-bottom:12px;display:flex;align-items:center;justify-content:center;gap:6px}
.exProg .svi{width:15px;height:15px}
.exTimer{display:inline-flex;align-items:center;gap:6px;background:var(--panel);border-radius:999px;padding:6px 12px;box-shadow:var(--shadow);font-weight:800;color:var(--violet)}
.exTimer.low{color:var(--bad)}
.exTimer .svi{width:16px;height:16px}
.exQ{background:var(--panel);border-radius:20px;padding:16px;margin-bottom:12px;box-shadow:var(--shadow)}
.exQn{font-size:11.5px;color:var(--violet);font-weight:800;margin-bottom:7px}
.exQt{font-size:16px;color:var(--text);font-weight:800;line-height:1.6;margin-bottom:12px}
.exOpts{display:grid;gap:9px}
.exOpt{display:flex;align-items:center;gap:10px;background:var(--panel2);border:1.5px solid var(--line);border-radius:16px;padding:12px 14px;cursor:pointer;font-size:14.5px;font-weight:700;color:var(--text);text-align:start;width:100%}
.exOpt .ol{width:28px;height:28px;border-radius:50%;background:var(--panel);display:grid;place-items:center;color:var(--violet);font-weight:900;font-size:13px;flex:none}
.exOpt.sel{border-color:var(--violet);background:rgba(14,77,67,.10)}
.exOpt.sel .ol{background:var(--violet);color:#fff}
.exOpt.ok{border-color:var(--ok);background:rgba(22,163,74,.12)}
.exOpt.bad{border-color:var(--bad);background:rgba(220,38,38,.10)}
.exStart,.exSubmit,.exGo2,.mok{display:block;width:100%;border:none;border-radius:999px;padding:14px;background:linear-gradient(145deg,var(--brand),var(--brand2));color:#fff;font-weight:900;font-size:15px;cursor:pointer;box-shadow:0 14px 26px -12px rgba(37,99,235,.7)}
.exCnts{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:12px 0}
.exCnt{border:1.5px solid var(--line);background:var(--panel);color:var(--text);border-radius:999px;padding:7px 14px;font-weight:800;cursor:pointer}
.exCnt.on{border-color:var(--violet);background:var(--violet);color:#fff}
.exBest{font-size:12px;color:var(--muted);margin-top:8px}
.exResult{text-align:center;background:var(--panel);border-radius:24px;padding:24px;box-shadow:var(--shadow)}
.exScore{font-size:44px;font-weight:900;color:var(--violet)}
.exVerd{font-weight:800;margin:4px 0 10px}

/* مكتبة الملفات - كروت */
.prod{display:flex;gap:12px;background:var(--panel);border-radius:20px;padding:12px;margin-bottom:12px;box-shadow:var(--shadow)}
.prod .pi{width:72px;height:88px;border-radius:14px;flex:none;display:grid;place-items:center;overflow:hidden;color:var(--brand);background:rgba(37,99,235,.08);position:relative}
.prod .pi img{width:100%;height:100%;object-fit:cover}
.prod .pi .svi{width:28px;height:28px}
.pb{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.pbTop{display:flex;align-items:flex-start;gap:8px}
.pbTop>b{flex:1;font-size:14.5px;font-weight:800;line-height:1.4;min-width:0}
.pbIcons{display:flex;gap:6px;flex:none}
.pb p{margin:0;font-size:12px;color:var(--muted);line-height:1.5}
.pmeta{font-size:11.5px;color:var(--muted);display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.pmeta .svi{width:13px;height:13px;color:#F59E0B}
.dot{width:3px;height:3px;border-radius:50%;background:var(--muted);display:inline-block}
.favBtn{width:34px;height:34px;border-radius:50%;border:none;background:var(--panel2);color:var(--muted);display:grid;place-items:center;cursor:pointer;flex:none}
.favBtn .svi{width:17px;height:17px}
.favBtn.on{color:#E11D48;background:rgba(225,29,72,.10)}
.favBtn.on .svi{fill:#E11D48}
.hot{position:absolute;right:6px;top:6px;display:inline-flex;align-items:center;gap:3px;font-size:9.5px;font-weight:800;color:#fff;background:var(--brand);padding:2px 7px;border-radius:999px}
.hot .svi{width:10px;height:10px}
.doneTag{position:absolute;left:6px;bottom:6px;display:inline-flex;align-items:center;gap:3px;font-size:9.5px;font-weight:800;color:#fff;background:var(--ok);padding:2px 7px;border-radius:999px}
.doneTag .svi{width:10px;height:10px}
.rate{display:flex;align-items:center;gap:2px}
.rate .st{color:#CBD5E1;cursor:pointer;display:inline-flex}
.rate .st .svi{width:14px;height:14px}
.rate .st.f{color:#F59E0B}
.rate .num{font-size:11px;color:var(--muted);margin-right:6px}
.prow{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:auto;flex-wrap:wrap}
.price{font-weight:900;color:var(--brand);font-size:14px}
.pacts{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}
.pacts .wa,.pacts .dl{display:inline-flex;align-items:center;gap:5px;border:none;border-radius:999px;padding:7px 12px;font-size:12px;font-weight:800;text-decoration:none;cursor:pointer;color:#fff;background:linear-gradient(145deg,var(--brand),var(--brand2))}
.pacts .wa{background:var(--panel2);color:var(--brand);border:1px solid var(--line)}
.pacts .svi{width:14px;height:14px}
.viewBar{display:flex;justify-content:flex-end;margin:0 0 10px}
.viewTog{display:inline-flex;background:var(--panel);border-radius:12px;padding:3px;box-shadow:var(--shadow)}
.viewTog button{border:none;background:none;color:var(--muted);width:34px;height:30px;border-radius:9px;display:grid;place-items:center;cursor:pointer}
.viewTog button.on{background:var(--brand);color:#fff}
.viewTog .svi{width:16px;height:16px}
.ggrid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.gcard{background:var(--panel);border-radius:20px;overflow:hidden;box-shadow:var(--shadow);cursor:pointer;position:relative}
.gcov{position:relative;height:150px;background:var(--panel2);display:grid;place-items:center;color:var(--brand)}
.gcov img{width:100%;height:100%;object-fit:cover}
.gb{padding:10px 12px}
.gb b{display:block;font-size:13px;font-weight:800;line-height:1.4}
.gb span{font-size:11px;color:var(--muted)}
.moreBtn{text-align:center;color:var(--brand);font-weight:800;font-size:14px;padding:12px;cursor:pointer;background:var(--panel);border-radius:999px;box-shadow:var(--shadow);margin-top:4px}
.annItem{background:var(--panel2);border-radius:16px;padding:12px 14px;margin-bottom:10px}

/* الشريط السفلي — حبوب عائمة + زر مركزي أزرق */
.nav{position:fixed;bottom:12px;left:50%;transform:translateX(-50%);width:min(440px,calc(100% - 24px));height:72px;background:var(--panel);border-radius:26px;box-shadow:0 16px 40px -14px rgba(14,27,61,.28);display:flex;align-items:center;justify-content:space-around;z-index:50;padding:0 6px}
.nav a{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:11px;font-weight:700;color:var(--muted);text-decoration:none;cursor:pointer;height:100%;border-radius:18px;transition:.2s}
.nav a .svi{width:21px;height:21px}
.nav a.on{color:var(--brand)}
.nav a.on{background:rgba(37,99,235,.09)}
.fab{position:relative;flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;cursor:pointer;height:100%;font-size:11px;font-weight:700;color:var(--muted)}
.fab .fb{width:58px;height:58px;border-radius:50%;margin-top:-30px;display:grid;place-items:center;background:linear-gradient(145deg,var(--violet),#3FBFA6);box-shadow:0 14px 26px -8px rgba(14,77,67,.7);border:5px solid var(--bg)}
.fab .fb .svi{width:26px;height:26px;color:#fff}
.fab em{font-style:normal;color:var(--violet);font-weight:800}
.fab.on em{color:var(--violet)}

/* القائمة الجانبية */
.drawer{position:fixed;inset:0;z-index:200;visibility:hidden;opacity:0;transition:.25s}
.drawer.on{visibility:visible;opacity:1}
.drScrim{position:absolute;inset:0;background:rgba(14,27,61,.38);}
.drPanel{position:absolute;top:0;bottom:0;right:0;width:min(330px,86%);background:var(--panel);padding:22px 18px;overflow-y:auto;transform:translateX(102%);transition:transform .3s cubic-bezier(.2,.8,.2,1);display:flex;flex-direction:column;gap:14px;border-radius:26px 0 0 26px;box-shadow:-20px 0 50px -20px rgba(14,27,61,.35)}
[dir=rtl] .drPanel{transform:translateX(102%)}
.drawer.on .drPanel{transform:translateX(0)}
.drawer{display:block}
.drX{position:absolute;top:14px;left:14px;width:36px;height:36px;border-radius:50%;border:none;background:var(--panel2);cursor:pointer}
.drX::before,.drX::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:2px;background:var(--text);border-radius:2px;transform:translate(-50%,-50%) rotate(45deg)}
.drX::after{transform:translate(-50%,-50%) rotate(-45deg)}
.drHead{display:flex;align-items:center;gap:12px;margin-top:34px}
.drHead b{display:block;font-size:17px;font-weight:900}
.drHead small{color:var(--muted);font-size:12px}
.drLg{width:52px;height:52px;border-radius:16px;overflow:hidden;display:grid;place-items:center;background:linear-gradient(145deg,var(--brand),var(--brand2));color:#fff;flex:none}
.drLg img{width:100%;height:100%;object-fit:cover}
.drL{display:flex;flex-direction:column;gap:6px}
.drL a,.drL button{display:flex;align-items:center;gap:12px;padding:12px 12px;border-radius:14px;color:var(--text);font-weight:700;font-size:14.5px;background:none;border:none;cursor:pointer;text-align:start;width:100%}
.drL a:hover,.drL button:hover{background:var(--panel2)}
.drL .svi{color:var(--brand);width:20px;height:20px}
.drTogs{display:flex;gap:8px;flex-wrap:wrap}
.drTog{flex:1;min-width:110px;display:flex;align-items:center;justify-content:center;gap:7px;padding:11px;border-radius:14px;background:var(--panel2);border:1px solid var(--line);color:var(--text);font-weight:800;font-size:13px;cursor:pointer}
.drTog .svi{width:18px;height:18px;color:var(--brand)}
.devFt{margin-top:auto;padding-top:12px;border-top:1px solid var(--line)}
.devCard{display:flex;align-items:center;gap:12px;background:var(--panel2);border-radius:18px;padding:12px;cursor:pointer}
.devCard .dg{width:44px;height:44px;border-radius:14px;overflow:hidden;display:grid;place-items:center;background:linear-gradient(145deg,var(--brand),var(--brand2));color:#fff;font-weight:900;flex:none}
.devCard .dg img{width:100%;height:100%;object-fit:cover}
.devCard .dt{flex:1;min-width:0}
.devCard .dt small{display:block;color:var(--muted);font-size:11.5px}
.devCard .dt b{font-size:14px;font-weight:900}
.devCard .devLbl{font-size:11px;color:var(--muted)}
.devCard .devBtn{color:var(--brand);font-size:12px;font-weight:800}
.devSheetOv{position:fixed;inset:0;z-index:260;background:rgba(14,27,61,.4);display:none;align-items:flex-end;justify-content:center;padding:14px}
.devSheetOv.on{display:flex}
.devSheet{width:min(520px,100%);background:var(--panel);border-radius:28px;padding:22px 20px 18px;position:relative;max-height:88vh;overflow-y:auto;box-shadow:0 -20px 50px -20px rgba(14,27,61,.4)}
.devShX{position:absolute;top:12px;right:12px;width:34px;height:34px;border-radius:50%;border:none;background:var(--panel2);cursor:pointer;color:var(--text)}
.devSig{text-align:center;font-weight:800;color:var(--muted);font-size:13px;margin-bottom:10px}
.devSheet .dg{width:70px;height:70px;border-radius:22px;margin:0 auto 10px;overflow:hidden;display:grid;place-items:center;background:linear-gradient(145deg,var(--brand),var(--brand2));color:#fff;font-size:28px;font-weight:900}
.devSheet .dg img{width:100%;height:100%;object-fit:cover}
.devSheet h3{text-align:center;margin:0 0 4px;font-size:18px;font-weight:900}
.devSheet .tg{text-align:center;color:var(--muted);font-size:13px;margin:0 0 14px}
.devActs{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-bottom:14px}
.devActs a{display:inline-flex;align-items:center;gap:6px;padding:10px 14px;border-radius:999px;background:var(--panel2);border:1px solid var(--line);color:var(--text);font-weight:800;font-size:13px;text-decoration:none}
.devActs a .svi{width:16px;height:16px;color:var(--brand)}
.shots{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
.shot{border-radius:14px;overflow:hidden;background:var(--panel2);height:120px}
.shot img{width:100%;height:100%;object-fit:cover}
.d3lbl{font-size:12px;color:var(--muted);text-align:center;margin:12px 0 6px;font-weight:700}

/* نوافذ */
.toast{position:fixed;left:50%;bottom:100px;transform:translate(-50%,20px);background:var(--navy);color:#fff;padding:11px 18px;border-radius:999px;font-size:13.5px;font-weight:700;opacity:0;pointer-events:none;transition:.3s;z-index:400;max-width:90%;text-align:center}
.toast.on{opacity:1;transform:translate(-50%,0)}
.modal{position:fixed;inset:0;z-index:250;background:rgba(14,27,61,.4);display:none;align-items:center;justify-content:center;padding:18px}
.modal.on{display:flex}
.mcard{width:min(420px,100%);background:var(--panel);border-radius:26px;padding:22px 20px;box-shadow:0 30px 60px -20px rgba(14,27,61,.4)}
.mcard h3{margin:0 0 12px;font-size:18px;font-weight:900;text-align:center}
.contactItem{display:flex;align-items:center;gap:12px;background:var(--panel2);border-radius:16px;padding:12px;margin-bottom:10px;text-decoration:none;color:var(--text)}
.contactItem b{font-size:14.5px;font-weight:800;color:var(--text)}
.contactItem p{margin:2px 0 0;color:var(--muted);font-size:12.5px;direction:ltr;text-align:start}

/* قارئ الملفات */
.reader{position:fixed;inset:0;z-index:270;background:var(--bg);display:none;flex-direction:column}
.reader.on{display:flex}
.rTop{display:flex;align-items:center;gap:10px;padding:12px 14px;background:var(--panel);box-shadow:var(--shadow)}
.rTop b{flex:1;font-size:15px;font-weight:800;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.rIco{width:40px;height:40px;border-radius:50%;background:var(--panel2);color:var(--text);display:grid;place-items:center;cursor:pointer;flex:none;text-decoration:none}
.rIco .svi{width:20px;height:20px}
.rIco.gold{color:var(--brand)}
.rStage{flex:1;overflow:hidden;display:flex;align-items:center;justify-content:center;padding:10px}
.rNav{display:flex;align-items:center;justify-content:center;gap:14px;padding:12px;background:var(--panel)}
.rNav button{width:44px;height:44px;border-radius:50%;border:none;background:var(--brand);color:#fff;cursor:pointer;font-size:18px;font-weight:900}
.rPage{font-weight:800;font-size:13px;color:var(--muted);min-width:70px;text-align:center}
.zoomOv{position:fixed;inset:0;z-index:280;background:rgba(10,16,32,.92);display:none;flex-direction:column}
.zoomOv.on{display:flex}
.zTop{display:flex;justify-content:space-between;align-items:center;padding:12px}
.zCtl{display:flex;gap:8px;align-items:center;color:#fff;font-weight:800}
.zCtl button{width:40px;height:40px;border-radius:50%;border:none;background:rgba(255,255,255,.14);color:#fff;font-size:20px;cursor:pointer}
.zStage{flex:1;overflow:auto;padding:12px}
.zStage img{display:block;margin:auto}
.nbWrap{padding:6px 2px 90px;color:var(--text)}
.nbHero{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;padding:14px 10px 18px;background:var(--panel);border:1px solid var(--line);border-radius:var(--r);box-shadow:0 10px 26px rgba(11,62,54,.09);margin-bottom:14px}
.nbLogo{width:120px;height:120px;object-fit:contain;border-radius:22px}
.nbHero h2{margin:4px 0 0;font-size:20px}
.nbHero p{margin:0;color:var(--muted);font-size:14px;line-height:1.7}
.nbSec{font-weight:800;margin:6px 2px 10px;font-size:15px}
.nbGrid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.nbBook{all:unset;cursor:pointer;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:16px 12px;display:flex;flex-direction:column;gap:6px;box-shadow:0 8px 20px rgba(11,62,54,.08);min-height:96px;box-sizing:border-box}
.nbBook b{font-size:16px;color:var(--brand)}
.nbBook span{font-size:12px;color:var(--muted);line-height:1.5}
.nbBtn{all:unset;cursor:pointer;display:block;text-align:center;padding:14px;border-radius:16px;background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;font-weight:800;box-sizing:border-box;width:100%}
.nbBtn.ghost{background:var(--panel);color:var(--brand);border:1px solid var(--line)}
.nbBtn[disabled]{opacity:.55}
.nbCard{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:16px;margin-bottom:12px}
.nbField{display:flex;flex-direction:column;gap:6px;margin-bottom:12px;font-size:14px;font-weight:700}
.nbField input,.nbField select{font:inherit;padding:12px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--text);box-sizing:border-box;width:100%}
.nbRow{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.nbChoices{display:flex;gap:8px}
.nbChoices button{all:unset;cursor:pointer;flex:1;text-align:center;padding:10px;border-radius:12px;border:1px solid var(--line);background:var(--panel);font-weight:800}
.nbChoices button.on{background:var(--brand);color:#fff;border-color:var(--brand)}
.nbQ{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:14px;margin-bottom:12px}
.nbQ h4{margin:0 0 10px;font-size:15px;line-height:1.7}
.nbOpt{all:unset;cursor:pointer;display:flex;gap:10px;align-items:center;padding:11px 12px;border-radius:12px;border:1px solid var(--line);margin-bottom:8px;box-sizing:border-box;width:100%;font-size:14px}
.nbOpt .nbL{width:26px;height:26px;border-radius:50%;background:var(--panel2,#EEF3FF);display:grid;place-items:center;font-weight:800;color:var(--brand);flex:none}
.nbOpt.on{border-color:var(--brand);background:rgba(14,77,67,0.10)}
.nbOpt.on .nbL{background:var(--brand);color:#fff}
.nbOpt.ok{border-color:#16a34a;background:rgba(22,163,74,.1)}
.nbOpt.bad{border-color:#e11d48;background:rgba(225,29,72,.08)}
.nbScore{text-align:center;padding:18px;border-radius:18px;background:linear-gradient(135deg,var(--brand),var(--brand2));color:#fff;margin-bottom:12px}
.nbScore b{font-size:34px;display:block}
.nbChips{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 12px}
.nbChips span{background:rgba(225,29,72,.1);color:#be123c;border-radius:999px;padding:6px 12px;font-size:13px;font-weight:700}
.nbSum{white-space:pre-wrap;line-height:1.9;font-size:14px}
.nbWhy{margin:10px 0 0;color:var(--muted);font-size:13px;line-height:1.7}
.nbSol{white-space:pre-wrap;line-height:1.9;font-size:14px}
.nbMsg{color:#be123c;font-weight:700;font-size:14px;margin:6px 0}
.nbTop{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px}
.nbTop button{all:unset;cursor:pointer;color:var(--brand);font-weight:800;font-size:14px}

/* ===== v3.3: ترتيب الواجهة (الشريط، الترحيب، الانضمام، العدّاد، البحث) ===== */
.ticker{position:relative;height:42px;padding:0!important;display:flex!important;align-items:center;overflow:hidden;border-radius:14px;margin:10px 0 14px!important;gap:0;white-space:nowrap}
.ticker .tkI{flex:none;width:42px;height:42px;display:grid;place-items:center;color:var(--brand);background:rgba(14,77,67,0.12)}
.ticker .tkI .svi{width:19px;height:19px}
.ticker .tkV{flex:1;position:relative;height:100%;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent)}
.ticker .tk{position:absolute!important;top:50%;right:0;padding:0!important;margin:0;display:inline-block;white-space:nowrap;font-weight:700;font-size:13.5px;color:var(--text)!important;
 transform:translate(calc(-1 * var(--tkc,400px)),-50%);animation:tjTick var(--tkd,18s) linear infinite!important}
@keyframes tjTick{from{transform:translate(calc(-1 * var(--tkc,400px)),-50%)}to{transform:translate(100%,-50%)}}
@media(prefers-reduced-motion:reduce){.ticker .tk{animation:none!important;transform:translate(0,-50%);right:12px;max-width:calc(100% - 24px);overflow:hidden;text-overflow:ellipsis}}
.greet{margin:4px 2px 14px!important}
.greet b{display:block;font-size:24px!important;font-weight:900;color:var(--text);line-height:1.35}
.greet span{display:block;font-size:14px!important;color:var(--muted);font-weight:600;margin-top:2px}
.examX{display:flex;align-items:center;gap:14px;background:var(--panel);border-radius:22px;padding:14px;margin:0 0 14px;box-shadow:var(--shadow);border:1px solid rgba(14,77,67,0.16)}
.examX .exN{flex:none;width:72px;height:72px;border-radius:18px;background:linear-gradient(145deg,var(--brand),var(--brand2,var(--brand)));color:var(--onBrand,#fff);display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1;box-shadow:0 10px 22px -12px var(--brand)}
.examX .exN b{font-size:30px;font-weight:900}.examX .exN small{font-size:12px;font-weight:800;margin-top:5px;opacity:.92}
.examX .exT{flex:1;min-width:0}
.examX .exT b{display:block;font-size:16px;font-weight:800;color:var(--text);line-height:1.55}
.examX .exT span{display:flex;align-items:center;gap:6px;font-size:13px;color:var(--muted);font-weight:600;margin-top:3px}
.examX .exT .svi{width:15px;height:15px;flex:none}
.examX .exBar{height:6px;border-radius:99px;background:rgba(14,77,67,0.14);margin-top:9px;overflow:hidden}
.examX .exBar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,var(--brand2,var(--brand)),var(--brand))}
.searchBar{position:relative}
.searchBar .sx{display:none;flex:none;width:30px;height:30px;border-radius:50%;border:0;background:rgba(138,135,152,0.14);color:var(--muted);cursor:pointer;font-size:15px;line-height:1}
.searchBar.has .sx{display:grid;place-items:center}
.srHead{display:flex;align-items:center;justify-content:space-between;margin:4px 2px 8px;font-size:13px;color:var(--muted);font-weight:700}
.srSec{font-size:13px;font-weight:800;color:var(--muted);margin:12px 4px 6px}
.srRow{display:flex;align-items:center;gap:12px;background:var(--panel);border-radius:16px;padding:12px 14px;margin-bottom:8px;box-shadow:var(--shadow);cursor:pointer}
.srRow .si{flex:none;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;color:var(--brand);background:rgba(14,77,67,0.12)}
.srRow .si .svi{width:20px;height:20px}
.srRow .st{flex:1;min-width:0}.srRow .st b{display:block;font-size:15px;color:var(--text);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.srRow .st small{display:block;font-size:12.5px;color:var(--muted);font-weight:600}
.srPath{font-size:12px;color:var(--muted);font-weight:600;margin:-4px 6px 10px}
.wrap{padding-bottom:130px!important}

/* ===== v3.4: حد المشاركة على الملفات + نافذة «لازم تشارك» ===== */
.shBadge{display:inline-flex;align-items:center;gap:6px;margin:6px 0 2px;padding:5px 11px;border-radius:99px;font-size:12.5px;font-weight:800;
 background:rgba(245,158,11,0.14);color:#b45309;border:1px solid rgba(245,158,11,0.30)}
.shBadge svg{width:14px;height:14px;flex:none}
.shBadge.ok{background:rgba(22,163,74,0.12);color:#15803d;border-color:rgba(22,163,74,0.28)}
.shChip{position:absolute;top:8px;right:8px;display:inline-flex;align-items:center;gap:4px;padding:3px 8px;border-radius:99px;background:rgba(15,23,42,.78);color:#fde68a;font-size:11.5px;font-weight:800;z-index:2}
.shChip svg{width:12px;height:12px}.shChip.ok{color:#86efac}
.gcov{position:relative}
@keyframes tjShake{0%,100%{transform:translateX(0)}15%{transform:translateX(-7px) rotate(-2deg)}30%{transform:translateX(7px) rotate(2deg)}45%{transform:translateX(-6px)}60%{transform:translateX(5px)}75%{transform:translateX(-3px)}90%{transform:translateX(2px)}}
.shk{animation:tjShake .55s ease both}
.shOv{position:fixed;inset:0;z-index:400;background:rgba(8,12,24,.55);display:none;align-items:flex-end;justify-content:center}
.shOv.on{display:flex}
.shBox{width:100%;max-width:520px;background:var(--panel);color:var(--text);border-radius:28px 28px 0 0;padding:12px 20px calc(22px + env(safe-area-inset-bottom));box-shadow:0 -14px 40px rgba(0,0,0,.25);text-align:center;animation:shUp .3s ease-out;max-height:92vh;overflow:auto}
@keyframes shUp{from{transform:translateY(60px);opacity:0}to{transform:none;opacity:1}}
.shGrab{width:44px;height:5px;border-radius:9px;background:rgba(138,135,152,0.40);margin:0 auto 14px}
.shLock{width:64px;height:64px;border-radius:20px;margin:0 auto 10px;display:grid;place-items:center;background:rgba(245,158,11,0.16);color:#d97706}
.shLock svg{width:32px;height:32px}.shLock.ok{background:rgba(22,163,74,0.15);color:#16a34a}
.shBox h3{margin:0 0 6px;font-size:21px;font-weight:900;display:inline-block}
.shBox p{margin:0 auto 12px;color:var(--muted);font-size:14.5px;line-height:1.8;max-width:380px;font-weight:600}
.shNum{font-size:15px;font-weight:800;color:var(--muted)}.shNum b{font-size:34px;color:var(--brand);font-weight:900;margin:0 4px}
.shBar{height:10px;border-radius:99px;background:rgba(14,77,67,0.14);overflow:hidden;margin:8px 0 14px}
.shBar i{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,var(--brand2,var(--brand)),var(--brand));transition:width .5s}
.shLink{display:flex;align-items:center;gap:8px;background:var(--panel2,var(--bg));border:1px solid var(--line);border-radius:14px;padding:8px 10px;margin-bottom:10px}
.shLink span{flex:1;direction:ltr;text-align:left;font-size:12.5px;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.shLink button{flex:none;border:0;border-radius:10px;padding:8px 14px;font-family:inherit;font-weight:800;background:var(--brand);color:var(--onBrand,#fff);cursor:pointer}
.shBtns{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.shBtns a,.shMore,.shGo,.shX{display:flex;align-items:center;justify-content:center;gap:8px;padding:13px;border-radius:999px;font-family:inherit;font-weight:800;font-size:15px;text-decoration:none;border:0;cursor:pointer}
.shBtns svg{width:19px;height:19px}
.shWA{background:#25d366;color:#05210f}.shTG{background:#229ed9;color:#fff}
.shMore{width:100%;margin-top:8px;background:transparent;color:var(--text);border:1.5px solid var(--line)}
.shGo{margin-top:8px;background:linear-gradient(145deg,#16a34a,#15803d);color:#fff}
.shX{width:100%;margin-top:6px;background:none;color:var(--muted);font-size:14px}

/* ===== v3.5 ===== */
.greet b{line-height:1.45!important;margin:0 0 6px!important;position:static!important}
.greet span{display:block!important;line-height:1.7!important;position:static!important;margin:0!important}
.ticker .tkI.snd{cursor:pointer;transition:background .2s,color .2s}
.ticker .tkI.snd:active{transform:scale(.94)}
.ticker .tkI.snd.on{background:var(--brand);color:var(--onBrand,#fff);animation:tkSnd 1.6s ease-in-out infinite}
@keyframes tkSnd{0%,100%{box-shadow:0 0 0 0 rgba(14,77,67,0.45)}50%{box-shadow:0 0 0 6px transparent}}

/* ===== v3.7: حماية المحتوى (منع النسخ وحفظ الصور) ===== */
html,body{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
input,textarea,select,[contenteditable="true"]{-webkit-user-select:text;user-select:text;-webkit-touch-callout:default}
img{-webkit-user-drag:none;user-drag:none;-webkit-touch-callout:none}
#book img,#zoomImg,.gcov img,.pi img,.cov img,.caro img,#rStage img{pointer-events:none!important}
.wm{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:5}
.wm div{position:absolute;inset:-50%;display:flex;flex-wrap:wrap;align-content:flex-start;gap:70px 46px;transform:rotate(-26deg);padding:20px}
.wm span{font:700 13px/1 system-ui,sans-serif;color:rgba(100,116,139,.2);text-shadow:0 0 1px rgba(255,255,255,.25);white-space:nowrap;direction:ltr}
.rStage,.zStage{position:relative}
.shieldMsg{position:absolute;inset:0;display:none;align-items:center;justify-content:center;z-index:6;color:#fff;font-weight:800;font-size:15px;text-align:center;padding:20px;pointer-events:none}
.reader.shield .rStage>*:not(.wm):not(.shieldMsg),.zoomOv.shield .zStage>*:not(.wm):not(.shieldMsg){filter:blur(22px) brightness(.6)}
.reader.shield .shieldMsg,.zoomOv.shield .shieldMsg{display:flex}
@media print{body *{display:none!important}body:after{content:"المحتوى محمي";display:block}}

/* ===== v3.9: صفحات المواد والملفات (لجوجل وللطلاب) ===== */
.seoBlk{margin:18px 2px 10px;padding:16px;border-radius:20px;background:var(--panel);box-shadow:var(--shadow);color:var(--text)}
.seoBlk .bc{font-size:12.5px;color:var(--muted);margin-bottom:8px;display:flex;flex-wrap:wrap;gap:4px;align-items:center}
.seoBlk .bc a{color:var(--brand);text-decoration:none;font-weight:700}
.seoBlk h1{font-size:18px;margin:0 0 6px;line-height:1.5}
.seoBlk h2{font-size:15px;margin:14px 0 6px;color:var(--text)}.seoBlk h2 a{color:inherit;text-decoration:none}
.seoBlk p{margin:0 0 6px;color:var(--muted);font-size:13.5px;line-height:1.8}
.seoBlk ul{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.seoBlk li{display:flex;justify-content:space-between;gap:10px;align-items:center;padding:8px 10px;border-radius:12px;background:rgba(14,77,67,0.05)}
.seoBlk li a{color:var(--text);text-decoration:none;font-weight:700;font-size:14px;flex:1;min-width:0}
.seoBlk li small{color:var(--muted);font-size:12px;white-space:nowrap}
.imgx{width:100%;height:100%;min-height:48px;display:flex;align-items:center;justify-content:center;color:rgba(148,163,184,.55);background:rgba(148,163,184,.08);border-radius:inherit}
.imgx svg{width:34%;max-width:44px;height:auto}

/* ===================== ثيم «فطن» v4.2.0 — نهاري أنيق + ليلي فاخر ===================== */

/* ====== الوضع النهاري: أنيق (Minimal Indigo) ====== */
html:not(.ds) body:not(.dark){
  --bg:#F5F2EA; --panel:#FFFFFF; --panel2:#F0ECE0; --line:#E7E0D2;
  --text:#15302A; --muted:#6E7E78; --brand:#0E4D43; --brand2:#1C8C7A; --violet:#1C8C7A; --gold:#C79A33; --navy:#0B3E36; --onBrand:#fff; --r:20px;
}
html:not(.ds) body:not(.dark){background:#FAFAFD!important}
html:not(.ds) body:not(.dark)::before{background:
  radial-gradient(640px 420px at 108% -6%,rgba(14,77,67,.07),transparent 60%),
  radial-gradient(560px 420px at -8% 6%,rgba(110,98,214,.05),transparent 60%)!important}
html:not(.ds) body:not(.dark) .top,
html:not(.ds) body:not(.dark) .ticker,
html:not(.ds) body:not(.dark) .cat,
html:not(.ds) body:not(.dark) .prod,
html:not(.ds) body:not(.dark) .exCard,
html:not(.ds) body:not(.dark) .exHero,
html:not(.ds) body:not(.dark) .exIntro,
html:not(.ds) body:not(.dark) .gcard,
html:not(.ds) body:not(.dark) .nbCard,
html:not(.ds) body:not(.dark) .nbHero,
html:not(.ds) body:not(.dark) .nbOpt,
html:not(.ds) body:not(.dark) .exOpt,
html:not(.ds) body:not(.dark) .nav{
  background:#ffffff!important;
  border:1px solid #ECECF4!important;box-shadow:0 10px 26px -18px rgba(40,40,80,.42)!important}
html:not(.ds) body:not(.dark) .cat,html:not(.ds) body:not(.dark) .prod,
html:not(.ds) body:not(.dark) .exCard,html:not(.ds) body:not(.dark) .gcard,
html:not(.ds) body:not(.dark) .nbCard,html:not(.ds) body:not(.dark) .nbHero,
html:not(.ds) body:not(.dark) .nbOpt{border-radius:20px!important}
html:not(.ds) body:not(.dark) .nav{border-radius:24px!important}
html:not(.ds) body:not(.dark) .cat .ca,html:not(.ds) body:not(.dark) .prod .pi{
  background:#EEF1FF!important;color:#0E4D43!important;box-shadow:none!important}
html:not(.ds) body:not(.dark) .secHead .cnt{background:#EEF1FF!important;border-color:#E1E5FF!important;color:#0E4D43!important}
html:not(.ds) body:not(.dark) .btnP,html:not(.ds) body:not(.dark) .nbBtn:not(.ghost),
html:not(.ds) body:not(.dark) .exStart,html:not(.ds) body:not(.dark) .exSubmit,html:not(.ds) body:not(.dark) .dl{
  background:#0E4D43!important;color:#fff!important;border:0!important;box-shadow:0 12px 24px -12px rgba(14,77,67,.5)!important}
html:not(.ds) body:not(.dark) .nav .fab{background:#0E4D43!important;box-shadow:0 10px 22px -8px rgba(14,77,67,.55)!important}
html:not(.ds) body:not(.dark) .exProg i,html:not(.ds) body:not(.dark) .bar i{background:linear-gradient(90deg,#0E4D43,#1C8C7A)!important}

/* ====== الوضع الليلي: فاخر (Aurora Night) ====== */
html:not(.ds) body.dark{
  --bg:#0C1A16; --panel:rgba(255,255,255,.05); --panel2:rgba(255,255,255,.04); --line:rgba(255,255,255,.10);
  --text:#E9F0EC; --muted:#9DB3AC; --brand:#2FB39A; --brand2:#53D1B4; --violet:#7FE3C9; --gold:#E9C46A; --navy:#06302A; --onBrand:#06211b; --r:22px;
}
html:not(.ds) body.dark{background:#141229!important}
html:not(.ds) body.dark::before{background:
  radial-gradient(640px 480px at 108% -6%,rgba(14,77,67,.30),transparent 60%),
  radial-gradient(560px 460px at -8% 10%,rgba(47,182,201,.18),transparent 60%),
  radial-gradient(620px 540px at 50% 120%,rgba(79,139,255,.16),transparent 62%)!important}
html:not(.ds) body.dark .top,
html:not(.ds) body.dark .ticker,
html:not(.ds) body.dark .cat,
html:not(.ds) body.dark .prod,
html:not(.ds) body.dark .exCard,
html:not(.ds) body.dark .exHero,
html:not(.ds) body.dark .exIntro,
html:not(.ds) body.dark .gcard,
html:not(.ds) body.dark .nbCard,
html:not(.ds) body.dark .nbHero,
html:not(.ds) body.dark .nbOpt,
html:not(.ds) body.dark .exOpt,
html:not(.ds) body.dark .nav{
  background:rgba(255,255,255,.05)!important;
  border:1px solid rgba(255,255,255,.09)!important;box-shadow:0 16px 40px -22px rgba(0,0,0,.6)!important}
html:not(.ds) body.dark .cat,html:not(.ds) body.dark .prod,html:not(.ds) body.dark .exCard,
html:not(.ds) body.dark .gcard,html:not(.ds) body.dark .nbCard,html:not(.ds) body.dark .nbHero,
html:not(.ds) body.dark .nbOpt{border-radius:22px!important}
html:not(.ds) body.dark .nav{border-radius:24px!important}
html:not(.ds) body.dark .cat .ca,html:not(.ds) body.dark .prod .pi{
  background:rgba(14,77,67,.2)!important;color:#C4B7FF!important;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)!important}
html:not(.ds) body.dark .secHead .cnt{background:rgba(14,77,67,.22)!important;border-color:rgba(14,77,67,.35)!important;color:#C4B7FF!important}
html:not(.ds) body.dark .btnP,html:not(.ds) body.dark .nbBtn:not(.ghost),
html:not(.ds) body.dark .exStart,html:not(.ds) body.dark .exSubmit,html:not(.ds) body.dark .dl{
  background:linear-gradient(135deg,#2FB39A,#0E4D43)!important;color:#fff!important;border:0!important;
  box-shadow:0 14px 30px -12px rgba(14,77,67,.6)!important}
html:not(.ds) body.dark .nav .fab{background:linear-gradient(145deg,#2FB39A,#1C8C7A)!important;box-shadow:0 12px 26px -8px rgba(14,77,67,.7)!important}
html:not(.ds) body.dark .exProg i,html:not(.ds) body.dark .bar i{background:linear-gradient(90deg,#2FB39A,#1C8C7A)!important}

/* ====== شاشة فطن: الكرة المتوهّجة خلف البومة (الوضعين) ====== */
html:not(.ds) .nbHero{position:relative;overflow:hidden}
html:not(.ds) .nbHero::before{content:"";position:absolute;top:-26px;left:50%;transform:translateX(-50%);
  width:210px;height:210px;border-radius:50%;z-index:0;filter:blur(2px);opacity:.92;
  background:#2FB39A}
html:not(.ds) body.dark .nbHero::before{opacity:.8;background:#2FB39A}
html:not(.ds) .nbHero>*{position:relative;z-index:1}
html:not(.ds) .nbHero .nbLogo{background:rgba(255,255,255,.6);border-radius:50%;padding:6px;
  box-shadow:0 16px 36px -14px rgba(90,70,180,.5),inset 0 0 0 1px rgba(255,255,255,.7)}
html:not(.ds) body.dark .nbHero .nbLogo{background:rgba(255,255,255,.1);box-shadow:0 18px 40px -14px rgba(14,77,67,.6),inset 0 0 0 1px rgba(255,255,255,.14)}


/* ===== اسأل فطن (محادثة) ===== */
html:not(.ds) .askWrap{max-height:calc(100vh - 226px);overflow-y:auto;display:flex;flex-direction:column;gap:14px;padding:6px 2px 10px}
html:not(.ds) .askHi{text-align:center;padding:28px 10px 6px}
/* الكرة اللامعة ثلاثية الأبعاد */
html:not(.ds) .askOrb{width:134px;height:134px;border-radius:50%;margin:4px auto 18px;position:relative;
  background:radial-gradient(42% 38% at 32% 27%,rgba(255,255,255,.96),rgba(255,255,255,0) 60%),radial-gradient(125% 125% at 70% 74%,#F6E3B0 0%,#E9C46A 34%,#3FBFA6 72%,#0E4D43 100%);
  box-shadow:0 24px 50px -16px rgba(130,110,230,.6),inset 0 -12px 26px -8px rgba(120,90,200,.4),inset 0 10px 22px -6px rgba(255,255,255,.75);
  animation:askFloat 5.5s ease-in-out infinite}
html:not(.ds) .askOrb::after{content:"";position:absolute;top:13%;left:19%;width:36%;height:26%;border-radius:50%;transform:rotate(-18deg);background:radial-gradient(circle,rgba(255,255,255,.92),rgba(255,255,255,0) 70%);filter:blur(1px)}
html:not(.ds) body.dark .askOrb{background:radial-gradient(42% 38% at 32% 27%,rgba(255,255,255,.72),rgba(255,255,255,0) 58%),radial-gradient(125% 125% at 70% 74%,#F0D28A 0%,#E9C46A 30%,#2FB39A 68%,#0E4D43 100%);
  box-shadow:0 26px 56px -14px rgba(100,80,255,.7),inset 0 -12px 28px -8px rgba(40,20,90,.55),inset 0 10px 22px -6px rgba(255,255,255,.5)}
@keyframes askFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
@media (prefers-reduced-motion:reduce){html:not(.ds) .askOrb{animation:none}}
html:not(.ds) .askHi h2{font-size:23px;color:var(--text);font-weight:800;margin:0} html:not(.ds) .askHi p{color:var(--muted);font-size:13.5px;margin-top:5px}
/* كروت الاقتراحات */
html:not(.ds) .askSug{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:16px 2px 6px}
html:not(.ds) .askSug button{position:relative;text-align:right;border:1px solid var(--line);background:var(--panel);border-radius:18px;padding:13px 13px 14px;cursor:pointer;color:var(--text);display:flex;flex-direction:column;gap:7px}
html:not(.ds) body.dark .askSug button{background:rgba(255,255,255,.05)}
html:not(.ds) .askSug .si{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;background:linear-gradient(135deg,#2FB39A,#0E4D43);color:#fff}
html:not(.ds) body.dark .askSug .si{background:linear-gradient(135deg,#2FB39A,#0E4D43);color:#fff}
html:not(.ds) .askSug b{font-size:13.5px} html:not(.ds) .askSug small{color:var(--muted);font-size:11.5px;line-height:1.5}
html:not(.ds) .askSug .sarr{position:absolute;top:12px;left:12px;color:var(--muted);opacity:.7}
/* الفقاعات */
html:not(.ds) .msg{display:flex;gap:9px;align-items:flex-end;max-width:92%}
html:not(.ds) .msg.mu{align-self:flex-end;flex-direction:row-reverse}
html:not(.ds) .msg.mb2{align-self:flex-start}
html:not(.ds) .msg .mb{background:linear-gradient(135deg,var(--brand),#1C8C7A);color:#fff;padding:11px 15px;border-radius:18px 4px 18px 18px;font-size:14px;line-height:1.75;box-shadow:0 10px 22px -12px rgba(14,77,67,.55)}
html:not(.ds) .msg .ua{width:30px;height:30px;border-radius:50%;flex:none;background:linear-gradient(135deg,#2FB39A,#0E4D43);display:grid;place-items:center;color:#fff}
html:not(.ds) body.dark .msg .ua{background:linear-gradient(135deg,#2FB39A,#0E4D43);color:#fff}
html:not(.ds) .msg .ma{width:32px;height:32px;border-radius:50%;flex:none;border:1px solid var(--line);background:var(--panel);object-fit:cover}
html:not(.ds) .msg .bubble{display:flex;flex-direction:column;gap:5px;align-items:flex-start}
html:not(.ds) .msg .bb{background:var(--panel);border:1px solid var(--line);color:var(--text);padding:11px 15px;border-radius:4px 18px 18px 18px;font-size:14px;line-height:1.9}
html:not(.ds) body.dark .msg .bb{background:rgba(255,255,255,.06)}
html:not(.ds) .mact{display:flex;gap:2px;padding-right:4px}
html:not(.ds) .mact button{border:0;background:transparent;color:var(--muted);cursor:pointer;width:30px;height:28px;border-radius:9px;display:grid;place-items:center}
html:not(.ds) .mact button:active{background:var(--line)}
html:not(.ds) .mact svg{width:15px;height:15px}
html:not(.ds) .typing{display:flex;gap:5px;align-items:center}
html:not(.ds) .typing span{width:7px;height:7px;border-radius:50%;background:var(--muted);animation:tp 1s infinite}
html:not(.ds) .typing span:nth-child(2){animation-delay:.15s} html:not(.ds) .typing span:nth-child(3){animation-delay:.3s}
@keyframes tp{0%,60%,100%{opacity:.3;transform:translateY(0)}30%{opacity:1;transform:translateY(-3px)}}
html:not(.ds) .askIn{position:sticky;bottom:0;display:flex;gap:9px;align-items:center;padding:10px 0 4px}
html:not(.ds) .askField{flex:1;display:flex;align-items:center;border:1px solid var(--line);background:var(--panel);border-radius:20px;padding:4px 6px 4px 16px}
html:not(.ds) .askField input{flex:1;border:0;background:transparent;padding:9px 0;font-size:14px;color:var(--text);outline:none}
html:not(.ds) .askSnd{background:linear-gradient(135deg,var(--brand),#1C8C7A);color:#fff;border:0;border-radius:50%;width:44px;height:44px;cursor:pointer;flex:none;display:grid;place-items:center;box-shadow:0 10px 20px -10px rgba(14,77,67,.6)}
html:not(.ds) .askSnd svg{width:19px;height:19px}


/* ===== تصميم جديد (AI-Native): هيرو اسأل فطن + عدّاد + كروت المواد ===== */
html:not(.ds) .askHero{position:relative;overflow:hidden;margin:4px 0 14px;border-radius:24px;padding:18px;color:#fff;cursor:pointer;background:linear-gradient(135deg,var(--brand),#1C8C7A);box-shadow:0 18px 38px -20px rgba(14,77,67,.7)}
html:not(.ds) body.dark .askHero{background:linear-gradient(135deg,#0E4D43,#1C8C7A)}
html:not(.ds) .askHero .ahOrb{position:absolute;right:-26px;top:-28px;width:132px;height:132px;border-radius:50%;background:radial-gradient(40% 40% at 35% 30%,rgba(255,255,255,.92),transparent 60%),radial-gradient(circle at 70% 70%,#E9C46A,#0E4D43);opacity:.9}
html:not(.ds) .askHero .ahTx{position:relative}
html:not(.ds) .askHero .ahTx b{font-size:19px;font-weight:800;display:block}
html:not(.ds) .askHero .ahTx small{font-size:12.5px;opacity:.92;display:block;margin-top:4px;line-height:1.6}
html:not(.ds) .askHero .ahBar{position:relative;margin-top:14px;background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.3);border-radius:15px;padding:10px 12px;display:flex;align-items:center;gap:8px;font-size:12.5px}
html:not(.ds) .askHero .ahBar svg{width:17px;height:17px;flex:none}
html:not(.ds) .askHero .ahBar span{flex:1;opacity:.92}
html:not(.ds) .askHero .ahBar em{background:#fff;color:var(--brand);border-radius:10px;padding:6px 13px;font-style:normal;font-weight:800;font-size:12px}
html:not(.ds) .cdStrip{display:flex;align-items:center;gap:12px;margin:0 0 14px;padding:12px 14px;border-radius:16px;background:var(--panel);border:1px solid var(--line)}
html:not(.ds) body.dark .cdStrip{background:rgba(255,255,255,.05)}
html:not(.ds) .cdStrip .cdN{font-size:30px;font-weight:800;color:var(--gold,#C79A33);line-height:1;font-variant-numeric:tabular-nums}
html:not(.ds) .cdStrip .cdTx{flex:1}
html:not(.ds) .cdStrip .cdTx b{font-size:14px;color:var(--text);display:block}
html:not(.ds) .cdStrip .cdTx small{font-size:11.5px;color:var(--muted)}
html:not(.ds) .cdStrip .cdIc{width:38px;height:38px;border-radius:11px;display:grid;place-items:center;background:rgba(14,77,67,0.12);color:var(--brand)}
html:not(.ds) .cdStrip .cdIc svg{width:20px;height:20px}
html:not(.ds) .grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
html:not(.ds) .catCover{position:relative;background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:15px;min-height:0;display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-start;gap:0;color:var(--text);box-shadow:0 8px 20px -16px rgba(30,27,75,.3)}
html:not(.ds) body.dark .catCover{background:rgba(255,255,255,.05)}
html:not(.ds) .catCover::before,html:not(.ds) .catCover::after{display:none!important}
html:not(.ds) .catCover .cov,html:not(.ds) .catCover .covIc{position:static;width:46px;height:46px;border-radius:13px;background:rgba(14,77,67,0.12);color:var(--brand);display:grid;place-items:center;overflow:hidden;margin-bottom:10px}
html:not(.ds) .catCover .cov img{width:100%;height:100%;object-fit:cover}
html:not(.ds) .catCover .covIc svg{width:23px;height:23px}
html:not(.ds) .catCover b{position:static;font-size:14.5px;color:var(--text);font-weight:800;text-shadow:none}
html:not(.ds) .catCover .cc{position:static;font-size:11.5px;color:var(--muted);margin-top:3px}
html:not(.ds) .catCover .cgo{position:absolute;top:13px;right:13px;color:var(--muted);opacity:.55}
html:not(.ds) .catCover .cgo svg{width:16px;height:16px}

/* ===== تطبيق التصميم الجديد على كل الشاشات ===== */
/* كروت الملفات */
html:not(.ds) .prod{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:14px;box-shadow:0 8px 20px -16px rgba(30,27,75,.28)}
html:not(.ds) body.dark .prod{background:rgba(255,255,255,.05)}
html:not(.ds) .prod .pi,html:not(.ds) .prod .pi.cover{background:#edeffe;border-radius:15px;color:var(--brand)}
html:not(.ds) body.dark .prod .pi,html:not(.ds) body.dark .prod .pi.cover{background:rgba(255,255,255,.07)}
html:not(.ds) .prod .pb b{font-size:15.5px}
/* أزرار الملف */
html:not(.ds) .dl{background:linear-gradient(135deg,var(--brand),#1C8C7A);color:#fff;border-radius:13px}
html:not(.ds) .wa{background:#edeffe;color:var(--brand);border:1px solid var(--line);border-radius:13px}
html:not(.ds) body.dark .wa{background:rgba(255,255,255,.07);color:var(--text);border-color:rgba(255,255,255,.12)}
html:not(.ds) .favBtn{background:var(--panel);border:1px solid var(--line);color:var(--muted);border-radius:11px}
html:not(.ds) body.dark .favBtn{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.12)}
/* كروت الامتحانات */
html:not(.ds) .exCard{background:var(--panel);border:1px solid var(--line);border-radius:18px}
html:not(.ds) body.dark .exCard{background:rgba(255,255,255,.05)}
html:not(.ds) .exCard .exIco{background:rgba(14,77,67,0.13);color:var(--brand);border-radius:13px}
/* تايل المجموعات */
html:not(.ds) .cat{background:var(--panel);border:1px solid var(--line);border-radius:20px;box-shadow:0 8px 20px -16px rgba(30,27,75,.28)}
html:not(.ds) body.dark .cat{background:rgba(255,255,255,.05)}
html:not(.ds) .cat .ca{background:rgba(14,77,67,0.12);color:var(--brand);border-radius:13px}
/* عناوين الأقسام */
html:not(.ds) .secHead h2{font-size:18px;font-weight:800}
html:not(.ds) .secHead .cnt{background:rgba(14,77,67,0.12);border-radius:20px;padding:3px 11px}
/* زر الرجوع */
html:not(.ds) .back{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:8px 13px;color:var(--text)}
html:not(.ds) body.dark .back{background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.1)}
/* شريط التنقل السفلي */
html:not(.ds) .nav{background:rgba(255,255,255,0.92);border-top:1px solid var(--line)}
html:not(.ds) body.dark .nav{background:rgba(20,18,41,.82)}
html:not(.ds) .nav a.on{background:linear-gradient(135deg,var(--brand),#1C8C7A);color:#fff}
html:not(.ds) body.dark .nav a.on{background:none;color:var(--brand)}
/* أزرار المزيد والحالات الفارغة */
html:not(.ds) .moreBtn{background:var(--panel);border:1px solid var(--line);border-radius:13px;color:var(--brand)}
html:not(.ds) body.dark .moreBtn{background:rgba(255,255,255,.05)}
html:not(.ds) .empty{background:var(--panel);border:1px solid var(--line);border-radius:18px;color:var(--muted)}
html:not(.ds) body.dark .empty{background:rgba(255,255,255,.04)}
/* صفحات فطن */
html:not(.ds) .nbCard{background:var(--panel);border:1px solid var(--line);border-radius:20px}
html:not(.ds) body.dark .nbCard{background:rgba(255,255,255,.05)}
html:not(.ds) .nbBtn{background:linear-gradient(135deg,var(--brand),#1C8C7A);color:#fff;border-radius:13px}
html:not(.ds) .nbBtn.ghost{background:var(--panel);color:var(--brand);border:1px solid var(--line)}
html:not(.ds) body.dark .nbBtn.ghost{background:rgba(255,255,255,.05);color:var(--text)}

/* ===== القائمة الجانبية (drawer) على الثيم الجديد ===== */
html:not(.ds) body:not(.dark) .drPanel{background:#ffffff!important;border-right:1px solid #ECECF4!important;box-shadow:-18px 0 50px -24px rgba(40,40,80,.4)}
html:not(.ds) body:not(.dark) .drL a{color:#38334F!important}
html:not(.ds) body:not(.dark) .drTog{color:#38334F!important}
html:not(.ds) body:not(.dark) .drX{background:#F4F5FB!important;border-color:#ECECF4!important;color:#8A8798!important}
html:not(.ds) body:not(.dark) .drL a.on{background:#EEF1FF!important;color:#0E4D43!important}
html:not(.ds) body:not(.dark) .drL a.on .svi{color:#0E4D43!important}
html:not(.ds) body.dark .drPanel{background:linear-gradient(185deg,#1A1440,#0E0B22)!important;border-right:1px solid rgba(255,255,255,.09)!important}
html:not(.ds) body.dark .drL a{color:#D6D2F0!important}
html:not(.ds) body.dark .drTog{color:#D6D2F0!important}
html:not(.ds) body.dark .drL a.on{background:rgba(14,77,67,.2)!important;color:#C4B7FF!important}
html:not(.ds) body.dark .drL a.on .svi{color:#C4B7FF!important}

</style>
</head>
<body>

<div id="splash">
  <div class="splashLogo" id="spLogo"></div>
  <div class="splashName" id="spName">Tawjihi</div>
  <div class="splashRing"></div>
</div>

<div class="wrap">
  <div class="top">
    <button class="menuBtn" id="menuBtn" onclick="openDrawer()" aria-label="القائمة"></button>
    <div class="brandWrap">
      <div class="hNames"><div class="tName" id="hName">Tawjihi</div><div class="tTag" id="hTag"></div></div>
      <div class="logo" id="hLogo"></div>
    </div>
  </div>
  <audio id="bgAudio" loop preload="none"></audio>
  <div class="ticker"><span class="tkI" id="tkI"></span><div class="tkV"><div class="tk" id="tk"></div></div></div>
  <div id="view"></div>
  <!--SEOBLK-->
</div>

<div class="nav">
  <a id="nvHome" class="on" onclick="goHome()"></a>
  <a id="nvFav" onclick="openFavs()"></a>
  <div class="fab" id="nvExam" onclick="openNebras()"><div class="fb"></div><em>فطن</em></div>
  <a id="nvAnn" onclick="openAnns(true)"></a>
  <a id="nvWa"></a>
</div>

<!-- القائمة الجانبية -->
<div class="drawer" id="drawer">
  <div class="drScrim" onclick="closeDrawer()"></div>
  <aside class="drPanel">
    <button class="drX" onclick="closeDrawer()" aria-label="سكّر"></button>
    <div class="drHead"><div class="drLg" id="drLogo"></div><div><b id="drName">Tawjihi</b><small id="drTag"></small></div></div>
    <nav class="drL" id="drNav"></nav>
    <div class="drTogs" id="drTogs"></div>
    <div class="devFt" id="devFt"></div>
  </aside>
</div>

<!-- نافذة عن المطوّر -->
<div class="devSheetOv" id="devSheetOv"><div class="devSheet" id="devSheet"></div></div>

<div class="toast" id="toast"></div>

<div class="modal" id="annModal"><div class="mcard">
  <h3 id="annH"></h3><div id="annList"></div>
  <button class="mok" onclick="closeAnns()">تمام، فهمت</button>
</div></div>

<div class="modal" id="contactModal"><div class="mcard">
  <h3 id="contactH"></h3><div id="contactList"></div>
  <button class="mok" onclick="closeContact()">إغلاق</button>
</div></div>

<div class="reader" id="reader">
  <div class="rTop">
    <div class="rIco" onclick="closeReader()" id="rCloseBtn" title="إغلاق"></div>
    <b id="rName">معاينة</b>
    <div class="rIco" id="rZoom" title="تكبير"></div>
    <a class="rIco gold" id="rDl" download title="تحميل"></a>
  </div>
  <div class="rStage" id="rStage"></div>
  <div class="rNav">
    <button id="rPrev" onclick="rPrev()"></button>
    <span class="rPage" id="rPage">—</span>
    <button id="rNext" onclick="rNext()"></button>
  </div>
</div>

<div class="zoomOv" id="zoomOv">
  <div class="zTop">
    <div class="rIco" id="zClose" onclick="closeZoom()"></div>
    <div class="zCtl"><button id="zOut" onclick="zAdj(-1)"></button><span id="zLvl">100%</span><button id="zIn" onclick="zAdj(1)"></button></div>
  </div>
  <div class="zStage" id="zStage"><img id="zoomImg" alt=""></div>
</div>

<script src="/assets/design.js"></script>
<script src="/assets/brands.js"></script>
<script src="/assets/join_widget.js"></script>
<script>
/* الصور: إذا صورة ما وصلت (النت ضعيف أو الغلاف لسا عم يتجهّز)، بنجرّب مرة كمان بعد ثانية ونص.
   وإذا ما زبطت، بنحط أيقونة ملف مرتّبة بدل علامة الصورة المكسورة. */
document.addEventListener('error',function(e){
  var t=e.target; if(!t||t.tagName!=='IMG'||t.hasAttribute('onerror'))return;
  var s=t.getAttribute('src')||''; if(!/\/api\/page|\/files\/|\/assets\//.test(s))return;
  if(!t.dataset.rt){t.dataset.rt='1';setTimeout(function(){t.src=s+(s.indexOf('?')<0?'?':'&')+'rt=1';},1500);return;}
  var ph=document.createElement('span');ph.className='imgx';
  ph.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>';
  t.replaceWith(ph);
},true);
</script>
<script>
const DB = __DATA__;
let DSC=null,DSC_THEME='';
applyDesignFromData();
const S = DB.settings||{};
const $ = s=>document.querySelector(s);
const esc = t=>(t==null?'':String(t)).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ===== أيقونات SVG ===== */
const IC={
 home:'<path d="M3 11l9-7 9 7"/><path d="M5 10v9h5v-6h4v6h5v-9"/>',
 grad:'<path d="M3 9l9-4 9 4-9 4z"/><path d="M7 11.5v3.5c0 1.4 10 1.4 10 0v-3.5"/><path d="M21 9v4"/>',
 book:'<path d="M5 4h11a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2z"/><path d="M9 4v15"/>',
 folder:'<path d="M3 7a2 2 0 0 1 2-2h3.5l2 2H19a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 grid:'<rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/>',
 mega:'<path d="M4 10v4h3l6 4V6L7 10z"/><path d="M17 9a3.5 3.5 0 0 1 0 6"/>',
 chat:'<path d="M4.5 5h15a1.5 1.5 0 0 1 1.5 1.5v7A1.5 1.5 0 0 1 19.5 15H10l-4.5 4v-4H4.5A1.5 1.5 0 0 1 3 13.5v-7A1.5 1.5 0 0 1 4.5 5z"/>',
 download:'<path d="M12 4v11"/><path d="M7.5 11l4.5 4.5 4.5-4.5"/><path d="M5 20h14"/>',
 file:'<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M9.5 13h5M9.5 16.5h5"/>',
 back:'<path d="M9 5l7 7-7 7"/>',
 gear:'<circle cx="12" cy="12" r="3.2"/><path d="M19.4 12.9a7.6 7.6 0 0 0 0-1.8l1.9-1.4-1.8-3.1-2.2 .9a7.6 7.6 0 0 0-1.6-.9L15.3 4h-3.6l-.4 2.6a7.6 7.6 0 0 0-1.6 .9l-2.2-.9-1.8 3.1 1.9 1.4a7.6 7.6 0 0 0 0 1.8l-1.9 1.4 1.8 3.1 2.2-.9a7.6 7.6 0 0 0 1.6 .9l.4 2.6h3.6l.4-2.6a7.6 7.6 0 0 0 1.6-.9l2.2 .9 1.8-3.1z"/>',
 search:'<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
 heart:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 share:'<circle cx="18" cy="5" r="2.4"/><circle cx="6" cy="12" r="2.4"/><circle cx="18" cy="19" r="2.4"/><path d="M8.1 10.9 15.9 6.1M8.1 13.1l7.8 4.8"/>',
 zin:'<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3M11 8v6M8 11h6"/>',
 zout:'<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3M8 11h6"/>',
 x:'<path d="M6 6l12 12M18 6L6 18"/>',
 star:'<path d="M12 3.4l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L3.5 9.6l5.9-.9z"/>',
 pen:'<path d="M14.5 5.5l4 4M4 20l1-4L16 5a2.1 2.1 0 0 1 3 3L8 19z"/>',
 clip:'<rect x="6" y="4" width="12" height="17" rx="2"/><rect x="9" y="2.4" width="6" height="3.6" rx="1.2"/><path d="M9 11h6M9 15h6"/>',
 abc:'<path d="M4 17l2.4-7 2.4 7M4.9 14.6h3M12 17V8h2.6a2 2 0 0 1 0 4H12m0 0h3a2.2 2.2 0 0 1 0 5h-3M20 9.5V17"/>',
 clock:'<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 sun:'<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.5M12 19v2.5M4.6 4.6l1.8 1.8M17.6 17.6l1.8 1.8M2.5 12H5M19 12h2.5M4.6 19.4l1.8-1.8M17.6 6.4l1.8-1.8"/>',
 moon:'<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5z"/>',
 check:'<path d="M5 12.5l4.2 4.2L19 7.3"/>',
 install:'<path d="M12 3v11m0 0l-4-4m4 4l4-4M5 20h14"/>',
 grid2:'<rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/>',
 list:'<path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/>',
 vol:'<path d="M4 9.5v5h3l5 4V5.5l-5 4z"/><path d="M15.5 9.2a3.6 3.6 0 0 1 0 5.6"/><path d="M18 6.6a7 7 0 0 1 0 10.8"/>',
 mute:'<path d="M4 9.5v5h3l5 4V5.5l-5 4z"/><path d="M16 10l5 4M21 10l-5 4"/>',
 exam:'<path d="M6 3h9l4 4v14a0 0 0 0 1 0 0H6z" fill="none"/><path d="M14 3v4h4"/><path d="M8.5 12.5l1.5 1.5 3-3"/><path d="M8.5 17.5h7"/>',
 timer:'<circle cx="12" cy="13" r="8"/><path d="M12 13V9M9 2h6"/>',
 trophy:'<path d="M7 4h10v4a5 5 0 0 1-10 0z"/><path d="M7 5H4v2a3 3 0 0 0 3 3M17 5h3v2a3 3 0 0 1-3 3"/><path d="M10 14h4M9 20h6M12 14v6"/>',
 xmark:'<path d="M6 6l12 12M18 6L6 18"/>',
 menu:'<path d="M4 7h16M4 12h16M4 17h16"/>',
 bolt:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 sparkles:'<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/>',
 palette:'<path d="M12 3a9 9 0 1 0 0 18c1 0 1.6-.8 1.6-1.7 0-.9-.7-1.4-.7-2.1 0-.8.6-1.2 1.4-1.2H16a4 4 0 0 0 4-4c0-4.4-3.6-7-8-7z"/><circle cx="7.5" cy="12" r="1"/><circle cx="10" cy="8" r="1"/><circle cx="15" cy="8" r="1"/>',
 whatsapp:'<path d="M12 3a9 9 0 0 0-7.7 13.6L3 21l4.6-1.2A9 9 0 1 0 12 3z"/>',
 telegram:'<path d="M21.5 4.3 2.8 11.6c-.8.3-.8 1 0 1.2l4.8 1.5L19 6.5c.4-.3.8 0 .5.3l-9.3 8.4-.3 4.3c.4 0 .6-.2.8-.4l2.3-2.2 4.8 3.5c.9.5 1.5.2 1.7-.8l3-14c.2-1-.4-1.4-1-1z"/>',
 bag:'<path d="M6 8h12l-1 12H7zM9 8a3 3 0 0 1 6 0"/>'
};
function ic(n,cls){return '<svg class="svi '+(cls||'')+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+(IC[n]||'')+'</svg>'}

/* الثيم */


/* الهيدر واللوجو */
function setLogo(el,txtSize){
  if(S.logo_url){el.classList.add('img');el.innerHTML='<img src="'+esc(S.logo_url)+'" alt="">';}
  else{el.innerHTML='<span>'+esc((S.store_name||'T').trim().slice(0,7))+'</span>';}
}
setLogo($('#hLogo')); setLogo($('#spLogo'));
$('#hName').textContent=S.store_name||'Tawjihi';
$('#spName').textContent=S.store_name||'Tawjihi';
$('#hTag').textContent=S.tagline||'';
document.title=S.store_name||'Tawjihi';
$('#tk').textContent=(S.ticker_text||'').replace(/\s*\n+\s*/g,'   •   ');if(!S.ticker_text){const tk0=document.querySelector('.ticker');if(tk0)tk0.style.display='none';}
try{$('#tkI').innerHTML=ic('mega');}catch(e){}
function tkSize(){const t=$('#tk'),v=t&&t.parentElement;if(!t||!v||!v.clientWidth)return;const cw=v.clientWidth,w=t.scrollWidth;v.style.setProperty('--tkc',cw+'px');t.style.setProperty('--tkc',cw+'px');t.style.setProperty('--tkd',Math.max(10,Math.round((cw+w)/55))+'s');}
setTimeout(tkSize,60);addEventListener('resize',tkSize);
$('#nvHome').innerHTML=ic('home')+'الرئيسية';
$('#nvExam .fb').innerHTML=ic('exam');
$('#nvFav').innerHTML=ic('heart')+'المفضّلة';
$('#nvAnn').innerHTML=ic('mega')+'التعليمات';
$('#nvWa').innerHTML=ic('chat')+'تواصل';
$('#menuBtn').innerHTML=ic('menu');
function toast(m){const t=$('#toast');if(!t)return;t.textContent=m;t.classList.add('on');setTimeout(()=>t.classList.remove('on'),1700);}
/* الوضع الفاتح */
function applyTheme(){let t='light';try{t=localStorage.getItem('tj_theme')||'light'}catch(e){}const dk=(DSC_THEME||t)==='dark';document.body.classList.toggle('dark',dk);document.documentElement.dataset.theme=dk?'dark':'light';}
/* ===== استوديو التصميم (محرّك أورنتس) ===== */
function applyDesign(d){
  const G=window.DSGEN,root=document.documentElement;
  DSC=G&&d&&!d.off?G.clean(d):null;
  let st=document.getElementById('dsCss');if(!st){st=document.createElement('style');st.id='dsCss';document.head.appendChild(st);}
  try{st.textContent=DSC?G.css(DSC):'';if(DSC)G.loadFonts(DSC);}catch(e){st.textContent='';console.error(e);}
  root.classList.toggle('ds',!!DSC);
  applyTheme();
}
function applyDesignFromData(){try{applyDesign(JSON.parse((DB.settings||{}).design_live||'null'));}catch(e){applyDesign(null);}}
if(PREVIEW_KEY()){window.addEventListener('message',e=>{if(e.origin!==location.origin)return;const m=e.data||{};
  if(m.type==='ds-apply'){applyDesign(m.design||{off:true});}
  if(m.type==='ds-theme'){DSC_THEME=m.mode==='dark'||m.mode==='light'?m.mode:'';applyTheme();}});
  try{parent.postMessage({type:'ds-ready'},location.origin);}catch(e){}}
function PREVIEW_KEY(){try{const k=new URLSearchParams(location.search).get('ds_preview')||'';return k&&window.parent!==window?k:'';}catch(e){return '';}}
function toggleTheme(){let c='light';try{c=localStorage.getItem('tj_theme')||'light';localStorage.setItem('tj_theme',c==='dark'?'light':'dark')}catch(e){}applyTheme();applyStoreBg();}
/* ===== خلفية المتجر من الإدارة (شكل المتجر) ===== */
function applyStoreBg(){
  if(typeof S==='undefined')return;
  const bd=document.body,rt=document.documentElement;
  bd.style.removeProperty('background-image');bd.style.removeProperty('background-size');bd.style.removeProperty('background-attachment');rt.style.removeProperty('--bg');
  if(!bd.classList.contains('dark'))return;      /* الوضع الفاتح يستعمل ألوانه */
  const t=S.bg_type||'navy';if(t==='navy')return; /* الافتراضي = تصميم CSS */
  const c1=S.bg1||'#0a1020',c2=S.bg2||'#1a0f2e';
  rt.style.setProperty('--bg',c1);
  if(t==='gradient'){bd.style.backgroundImage='linear-gradient(160deg,'+c1+' 0%,'+c2+' 100%)';bd.style.backgroundAttachment='fixed';}
  else if(t==='pattern'){
    if((S.bg_pattern||'dots')==='grid'){bd.style.backgroundImage='linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px)';bd.style.backgroundSize='26px 26px';}
    else{bd.style.backgroundImage='radial-gradient(rgba(255,255,255,.055) 1.1px,transparent 1.1px)';bd.style.backgroundSize='18px 18px';}
    bd.style.backgroundAttachment='fixed';
  }
}
applyTheme();
/* PWA */
let _dp=null;
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();_dp=e;const b=$('#installBtn');if(b){b.style.display='';b.innerHTML=ic('install');}});
function doInstall(){if(_dp){_dp.prompt();_dp.userChoice.finally(()=>{_dp=null;const b=$('#installBtn');if(b)b.style.display='none';});}else toast('افتح قائمة المتصفح واختر «إضافة إلى الشاشة الرئيسية»');}

/* ===== الصوت: موسيقى خلفية أو قراءة صوتية ===== */
window._soundOn=false;
function soundIcon(){const b=$('#soundBtn');if(b)b.innerHTML=ic(window._soundOn?'vol':'mute');const t=$('#tkI');if(t&&t.classList.contains('snd')){t.innerHTML=ic(window._soundOn?'vol':'mute');t.classList.toggle('on',!!window._soundOn);t.title=window._soundOn?'إيقاف الصوت':'شغّل الصوت';}}
function initSound(){
  const mode=S.sound_mode||'off';const b=$('#soundBtn'),t=$('#tkI');
  const on=!(mode==='off'||(mode==='music'&&!S.sound_url));
  if(b)b.style.display=on?'':'none';
  if(t){t.classList.toggle('snd',on);t.onclick=on?toggleSound:null;if(on){t.setAttribute('role','button');t.setAttribute('aria-label','الصوت');}}
  if(!on)return;
  if(mode==='music'){const a=$('#bgAudio');if(a&&S.sound_url){a.src=esc(S.sound_url);a.volume=.5;}}
  let saved=false;try{saved=localStorage.getItem('tj_sound')==='1';}catch(e){}
  window._soundOn=false;soundIcon();
  if(saved)setTimeout(()=>startSound(true),400);
}
function startSound(silent){
  const mode=S.sound_mode||'off';
  if(mode==='music'){const a=$('#bgAudio');if(!a)return;a.play().then(()=>{window._soundOn=true;soundIcon();}).catch(()=>{window._soundOn=false;soundIcon();if(!silent)toast('اضغط زر الصوت للتشغيل');});}
  else if(mode==='speech'){window._soundOn=true;soundIcon();if((S.ticker_text||'').trim()){try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(String(S.ticker_text).replace(/\n+/g,'. '));u.lang='ar-SA';u.rate=.95;u.onend=function(){window._soundOn=false;soundIcon();};speechSynthesis.speak(u);}catch(e){}}else speakSlide();}
}
function stopSound(){const mode=S.sound_mode||'off';if(mode==='music'){const a=$('#bgAudio');if(a)a.pause();}else if(mode==='speech'){try{speechSynthesis.cancel();}catch(e){}}window._soundOn=false;soundIcon();}
function toggleSound(){if(window._soundOn){stopSound();try{localStorage.setItem('tj_sound','0');}catch(e){}}else{startSound(false);try{localStorage.setItem('tj_sound','1');}catch(e){}}}
function speakSlide(){
  if((S.sound_mode||'off')!=='speech'||!window._soundOn)return;
  try{speechSynthesis.cancel();
    const sl=(DB.slides||[])[caroI]||{};
    let txt=((sl.title||'')+'. '+(sl.subtitle||'')).trim();
    if(!txt)txt=(S.welcome_msg||'').trim();
    if(!txt)return;
    const u=new SpeechSynthesisUtterance(txt);u.lang='ar-SA';u.rate=.95;
    const vs=speechSynthesis.getVoices();const av=vs.find(v=>/ar/i.test(v.lang));if(av)u.voice=av;
    speechSynthesis.speak(u);
  }catch(e){}
}
if('serviceWorker' in navigator){window.addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{}));}
/* تم التحميل + التقييم محلياً */
function dones(){try{return JSON.parse(localStorage.getItem('tj_done')||'[]')}catch(e){return[]}}
function isDone(id){return dones().indexOf(id)>=0}
function markDone(id){let d=dones();if(d.indexOf(id)<0){d.push(id);try{localStorage.setItem('tj_done',JSON.stringify(d))}catch(e){}}}
function myRatings(){try{return JSON.parse(localStorage.getItem('tj_rated')||'{}')}catch(e){return{}}}
$('#annH').innerHTML=ic('mega')+'<span>تعليمات وإعلانات</span>';
const WA=(S.whatsapp||'').replace(/[^0-9]/g,'');
$('#nvWa').setAttribute('onclick','openContact()');

/* سبلاش */
function hideSplash(){setTimeout(()=>$('#splash').classList.add('hide'),120)}
function flashSplash(cb){$('#splash').classList.remove('hide');setTimeout(()=>{cb&&cb();hideSplash();},600)}

/* كاروسيل */
let caroI=0,caroN=0,caroTimer=null;
function caroHTML(){
  const sl=DB.slides||[];if(!sl.length)return '';caroN=sl.length;
  const s=sl.map((x,i)=>{const img=x.image?('background-image:url('+esc(x.image)+')'):'';
    return '<div class="slide '+(i===0?'cur ':'')+(x.image?'hasImg':'')+'" style="'+img+'"><div class="sv"></div><b>'+esc(x.title||'')+'</b>'+(x.subtitle?'<span>'+esc(x.subtitle)+'</span>':'')+'</div>';}).join('');
  const d=sl.map((_,i)=>'<i class="'+(i===0?'on':'')+'"></i>').join('');
  return '<div class="caro"><div class="caroTrack" id="caroTrack">'+s+'</div>'+(sl.length>1?'<div class="dots" id="dots">'+d+'</div>':'')+'</div>';
}
function caroGo(i){if(!caroN)return;caroI=(i+caroN)%caroN;const t=$('#caroTrack');if(t){t.style.transform='translateX('+(caroI*100)+'%)';[...t.children].forEach((x,k)=>x.classList.toggle('cur',k===caroI));}const d=$('#dots');if(d)[...d.children].forEach((x,k)=>x.classList.toggle('on',k===caroI));if(window._soundOn&&(S.sound_mode==='speech'))speakSlide();}
function caroStart(){clearInterval(caroTimer);if(caroN>1)caroTimer=setInterval(()=>caroGo(caroI+1),4200);}

/* عروض — نظام 3 مستويات + بحث/مفضلة/عدّاد تحميل */
const prods=()=>DB.products||[];
const grps=()=>DB.groups||[];
const filesInCat=id=>prods().filter(p=>p.cat_id===id);
const groupsInCat=id=>grps().filter(g=>g.cat_id===id);
const CAT_ICONS=['grad','book','pen','clip','abc','star','folder'];
function catIcon(c,i){return c.image?('<img src="'+esc(c.image)+'">'):(c.emoji?('<span style="font-size:26px">'+esc(c.emoji)+'</span>'):ic(CAT_ICONS[i%CAT_ICONS.length]));}
function grpIcon(g){return g.image?('<img src="'+esc(g.image)+'">'):ic('folder')}
function tile(onclick,iconHtml,title,sub){return '<div class="cat" onclick="'+onclick+'"><div class="ca">'+iconHtml+'</div><b>'+esc(title)+'</b><div class="cp">'+esc(sub)+'</div></div>';}
function secHead(icn,title,cnt,unit){return '<div class="secHead"><span class="hi">'+ic(icn)+'</span><h2>'+esc(title)+'</h2>'+(cnt!=null?'<span class="cnt">'+cnt+' '+unit+'</span>':'')+'</div>';}
/* كرت مادة بغلاف (صورة أو تدرّج) + اسم فقط */
const CAT_THEMES=[['#1b4b8f','#0a1d3d'],['#5a2e6f','#1d0d2e'],['#1f7a5f','#07271d'],['#9a3b2e','#3a0f0a'],['#3a3f8f','#12163a'],['#1f7a4f','#0a2e1d'],['#8a5a1e','#2a1a08'],['#2e5a8f','#0d1b30']];
function catCover(c,i){
  const n=filesInCat(c.id).length+groupsInCat(c.id).length;
  const ic1=c.image?('<span class="cov"><img src="'+esc(c.image)+'" alt=""></span>'):('<span class="covIc">'+ic(CAT_ICONS[i%CAT_ICONS.length])+'</span>');
  return '<div class="catCover" onclick="openCat('+c.id+')"><span class="cgo">'+ic('back')+'</span>'+ic1+'<b>'+esc(c.name)+'</b><span class="cc">'+n+' ملف</span></div>';
}
function joinCard(){if(!window.JW)return '';const JS=Object.assign({join_wa_sub:'آخر الأخبار والملفات أول بأول'},S);let h=JW.render(JS,{});
  if(!h&&WA)h=JW.render(JS,{items:[{k:'wa',url:'https://wa.me/'+WA,title:(S.join_wa_text||'').trim()||'انضم لمجتمعنا على واتساب',sub:S.join_wa_sub==null?'آخر الأخبار والملفات أول بأول':String(S.join_wa_sub)}]});
  return h||'';}
document.addEventListener('click',function(e){const b=e.target.closest&&e.target.closest('[data-lnk]');if(!b)return;const u=b.getAttribute('data-lnk');if(!u||u==='#')return;e.preventDefault();window.open(u,'_blank','noopener');});
/* ===== القائمة الجانبية ===== */
function openDrawer(){buildDrawer();document.getElementById('drawer').classList.add('on');document.body.style.overflow='hidden';}
function closeDrawer(){document.getElementById('drawer').classList.remove('on');document.body.style.overflow='';}
function drGo(fn){closeDrawer();setTimeout(fn,180);}
function buildDrawer(){
  const lg=document.getElementById('drLogo');
  if(S.logo_url){lg.classList.add('img');lg.innerHTML='<img src="'+esc(S.logo_url)+'">';}else{lg.classList.remove('img');lg.textContent=(S.store_name||'T').trim().slice(0,1);}
  document.getElementById('drName').textContent=S.store_name||'Tawjihi';
  document.getElementById('drTag').textContent=S.tagline||'';
  const links=[['home','الرئيسية','drGo(goHome)',true],['grid','المواد الدراسية','drGo(goHome)'],['exam','فطن AI','drGo(openNebras)'],['heart','المفضّلة','drGo(openFavs)'],['mega','التعليمات','drGo(function(){openAnns(true)})'],['chat','تواصل معنا','drGo(openContact)']];
  document.getElementById('drNav').innerHTML=links.map(l=>'<a class="'+(l[3]?'on':'')+'" onclick="'+l[2]+'">'+ic(l[0])+l[1]+'</a>').join('');
  const dark=document.body.classList.contains('dark');
  let togs='<button class="drTog" onclick="toggleTheme()">'+ic(dark?'sun':'moon')+(dark?'الوضع الفاتح':'الوضع الداكن')+'</button>';
  if(S.sound_mode&&S.sound_mode!=='off')togs+='<button class="drTog" onclick="toggleSound()">'+ic('vol')+'الصوت</button>';
  if(window._canInstall)togs+='<button class="drTog" onclick="doInstall()">'+ic('install')+'تثبيت التطبيق</button>';
  document.getElementById('drTogs').innerHTML=togs;
  document.getElementById('devFt').innerHTML=devCardHTML();
}
/* ===== توقيع المطوّر + نافذة «متاجر من تصميمنا» ===== */
function devData(){return DB.dev||{};}
function devMono(d){return (d.name||'O').trim().slice(0,1).toUpperCase();}
function devCardHTML(){const d=devData();if(!d||!d.on)return '';
  const logo=d.logo?'<span class="devIco md" style="background-image:url(\''+esc(d.logo)+'\')"></span>':'<span class="devIco md devMono">'+devMono(d)+'</span>';
  return '<div class="dev"><span class="devLbl">'+esc(d.tagline||'برمج بإتقان بواسطة')+'</span><button class="devCard" onclick="openDevSheet()">'+logo+'<span class="dtx"><b>'+esc(d.name_ar||d.name||'')+'</b><i class="devWm">'+esc(d.name||'')+'</i><small>تصميم وبرمجة متاجر وبوتات تيليجرام</small></span><span class="dgo">'+ic('back')+'</span></button></div>';
}
function openDevSheet(){
  const d=devData();const nm=d.name_ar||d.name||'',wm=d.name||'';
  const wa=d.whatsapp?'https://wa.me/'+d.whatsapp+'?text='+encodeURIComponent('مرحباً '+nm+'\nشفت متجر «'+(S.store_name||'توجيهي')+'» وبدي متجر أو بوت مثله.'):'';
  const logo=d.logo?'<span class="devIco lg" style="background-image:url(\''+esc(d.logo)+'\');background-size:cover"></span>':'<span class="devIco lg devMono">'+devMono(d)+'</span>';
  const shots=Array.isArray(d.showcase)?d.showcase.filter(Boolean):[];
  let cards;
  if(shots.length){const n=shots.length,rad=Math.round(Math.max(178,90/Math.tan(Math.PI/Math.max(n,2)))),ang=360/n;
    cards=shots.map((u,i)=>'<div class="d3c" style="transform:rotateY('+(i*ang).toFixed(2)+'deg) translateZ('+rad+'px)"><img class="d3img" src="'+esc(u)+'" alt="" loading="lazy" onerror="this.closest(\'.d3c\').style.display=\'none\'"></div>').join('');}
  else{const th=[['#111115','#2b2119','#d8b45e'],['#0a1d38','#123a6b','#5aa2ff'],['#06302b','#0d564b','#2ecfa9'],['#2a0f3e','#4d1d6b','#bb82ff'],['#3a1405','#612c12','#ff914d'],['#36081d','#661a3c','#ff6fa0']];
    cards=th.map(([a2,b2,ac],i)=>'<div class="d3c" style="transform:rotateY('+(i*60)+'deg) translateZ(175px)"><span class="d3s" style="background:linear-gradient(165deg,'+a2+','+b2+')"><span class="d3hd"><i style="background:'+ac+'"></i><b></b></span><span class="d3bn" style="background:linear-gradient(120deg,'+ac+'55,transparent)"></span><span class="d3g"><i></i><i></i><i></i><i></i></span></span></div>').join('');}
  const feats=[['bag','متجر داخل تيليجرام','واجهة سريعة بتجربة تطبيق حقيقي'],['bolt','ربط تلقائي مع المزوّدين','الطلبات بتتنفذ ونتيجتها بتوصل لحالها'],['grid','لوحة تحكم كاملة','منتجات، طلبات، إيداعات وتقارير'],['pen','تصميم بهوية متجرك','ألوانك وشعارك بكل مكان']];
  const sheet=document.getElementById('devSheet');
  sheet.innerHTML='<button class="devShX" onclick="closeDevSheet()" aria-label="إغلاق">'+ic('x')+'</button>'+
    '<div class="v1Top">'+logo+'<b class="devNm">'+esc(nm)+'</b><i class="devWm">'+esc(wm)+'</i><span class="devRole">تصميم وبرمجة متاجر وبوتات تيليجرام</span></div>'+
    '<div class="d3lbl">'+ic('sparkles')+'متاجر من تصميمنا</div><div class="d3wrap" id="d3wrap"><div class="d3stage">'+cards+'</div></div>'+
    '<div class="devList">'+feats.map(([i,t2,x])=>'<div><span class="dI">'+ic(i)+'</span><p><b>'+t2+'</b><small>'+x+'</small></p></div>').join('')+'</div>'+
    '<div class="devActs">'+(wa?'<button class="devBtn wa" data-dv="wa">'+ic('whatsapp')+'اطلب متجرك الخاص</button>':'')+(d.telegram?'<button class="devBtn tg" data-dv="tg">'+ic('telegram')+'راسلنا على تيليجرام</button>':'')+'</div>'+
    '<div class="devSig"><span>صُمّم بإتقان</span><b>'+esc(wm)+'</b><span>© '+new Date().getFullYear()+'</span></div>';
  document.getElementById('devSheetOv').classList.add('on');
  const w=document.getElementById('d3wrap');
  if(w){const p=()=>w.classList.add('paused'),r=()=>w.classList.remove('paused');w.addEventListener('pointerdown',p);w.addEventListener('pointerup',r);w.addEventListener('pointercancel',r);w.addEventListener('pointerleave',r);}
  sheet.querySelectorAll('[data-dv]').forEach(bt=>bt.onclick=()=>window.open(bt.dataset.dv==='wa'?wa:'https://t.me/'+d.telegram,'_blank'));
}
function closeDevSheet(){document.getElementById('devSheetOv').classList.remove('on');}
document.addEventListener('click',function(e){if(e.target&&e.target.id==='devSheetOv')closeDevSheet();});
function fmtSize(b){b=+b||0;if(!b)return '';return b>=1048576?(b/1048576).toFixed(1)+' م.ب':Math.max(1,Math.round(b/1024))+' ك.ب';}
function favs(){try{return JSON.parse(localStorage.getItem('tj_favs')||'[]')}catch(e){return[]}}
function isFav(id){return favs().indexOf(id)>=0}
function toggleFav(id){let f=favs();const k=f.indexOf(id);if(k>=0)f.splice(k,1);else f.push(id);try{localStorage.setItem('tj_favs',JSON.stringify(f))}catch(e){}const el=document.querySelector('.favBtn[data-id="'+id+'"]');if(el)el.classList.toggle('on',isFav(id));if(_curView==='fav')render(favView(),false,'fav');}
function coverHtml(p){if(p.image)return '<img src="'+esc(p.image)+'">';if(p.file)return '<img loading="lazy" src="/api/page?f='+encodeURIComponent(p.file)+'&p=1&w=240">';return ic('file');}
function avgStars(p){return +p.rating_count?(p.rating_sum/p.rating_count):0;}
function metaHtml(p){const b=[];if(+p.rating_count)b.push(ic('star')+' '+avgStars(p).toFixed(1));if(+p.pages)b.push(p.pages+' صفحة');const s=fmtSize(p.size);if(s)b.push(s);if(+p.downloads)b.push(ic('download')+' '+p.downloads);return b.length?'<div class="pmeta">'+b.join('<i class="dot"></i>')+'</div>':'';}
function starsRow(p){const my=myRatings()[p.id];const fillTo=my||Math.round(avgStars(p));let s='';for(let n=1;n<=5;n++)s+='<span class="st'+(n<=fillTo?' f':'')+'" onclick="rate('+p.id+','+n+')">'+ic('star')+'</span>';const lbl=my?'تقييمك':(+p.rating_count?'('+p.rating_count+')':'قيّم');return '<div class="rate">'+s+'<span class="num">'+lbl+'</span></div>';}
async function rate(pid,n){const mr=myRatings();if(mr[pid]){toast('قيّمت هذا الملف مسبقاً');return;}mr[pid]=n;try{localStorage.setItem('tj_rated',JSON.stringify(mr))}catch(e){}try{const r=await(await fetch('/api/rate/'+pid,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({stars:n})})).json();if(r.ok){const p=prods().find(x=>x.id===pid);if(p){p.rating_sum=r.sum;p.rating_count=r.count;}}}catch(e){}toast('شكراً لتقييمك ⭐');if(_refresh)_refresh();}
function prodCard(p){
  const nm=esc(p.name).replace(/'/g,"");
  const hot=(+p.rating_count>=5&&avgStars(p)>=4.5)?'<span class="hot">'+ic('star')+'الأعلى تقييماً</span>':((+p.downloads>=20)?'<span class="hot">'+ic('star')+'الأكثر تحميلاً</span>':'');
  const done=isDone(p.id)?'<span class="doneTag">'+ic('check')+'تم</span>':'';
  let act='';
  if(p.file)act+='<button class="wa" onclick="openReader(\''+esc(p.file)+'\',\''+nm+'\')">'+ic('book')+'تصفّح</button>';
  if(p.file)act+='<a class="dl" href="/api/dl/'+p.id+'" onclick="return tjDl(event,\''+esc(p.file)+'\','+p.id+')">'+ic('download')+'تحميل</a>';
  if(+p.wa)act+='<button class="wa" onclick="orderWA(\''+nm+'\')">'+ic('chat')+'تواصل</button>';
  const fav='<button class="favBtn'+(isFav(p.id)?' on':'')+'" data-id="'+p.id+'" onclick="toggleFav('+p.id+')">'+ic('heart')+'</button>';
  const shr=p.file?'<button class="favBtn" onclick="shareFile(\''+esc(p.file)+'\',\''+nm+'\')">'+ic('share')+'</button>':'';
  return '<div class="prod"><div class="pi cover">'+coverHtml(p)+hot+done+'</div><div class="pb"><div class="pbTop"><b>'+esc(p.name)+'</b><div class="pbIcons">'+fav+shr+'</div></div>'+
    (p.descr?'<p>'+esc(p.descr)+'</p>':'')+metaHtml(p)+shareBadge(p)+starsRow(p)+
    '<div class="prow"><span class="price">'+esc(p.price||'')+'</span><div class="pacts">'+act+'</div></div></div></div>';
}
/* عرض شبكي */
let _fileView='list';try{_fileView=localStorage.getItem('tj_fileview')||'list'}catch(e){}
function setFileView(v){_fileView=v;try{localStorage.setItem('tj_fileview',v)}catch(e){}if(_refresh)_refresh();}
function viewBar(){return '<div class="viewBar"><div class="viewTog"><button class="'+(_fileView==='grid'?'on':'')+'" onclick="setFileView(\'grid\')">'+ic('grid2')+'</button><button class="'+(_fileView==='list'?'on':'')+'" onclick="setFileView(\'list\')">'+ic('list')+'</button></div></div>';}
function openReaderOr(id){const p=prods().find(x=>x.id===id);if(p&&p.file)openReader(p.file,esc(p.name).replace(/'/g,""));}
function prodTile(p){const cov=p.image?'<img src="'+esc(p.image)+'">':(p.file?'<img loading="lazy" src="/api/page?f='+encodeURIComponent(p.file)+'&p=1&w=260">':ic('file'));const done=isDone(p.id)?'<span class="doneTag">'+ic('check')+'تم</span>':'';return '<div class="gcard" onclick="openReaderOr('+p.id+')"><div class="gcov">'+cov+done+shareChip(p)+'</div><div class="gb"><b>'+esc(p.name)+'</b><span>'+(+p.pages?p.pages+' صفحة':'ملف')+'</span></div></div>';}
function renderFiles(list){if(!list.length)return '';if(_fileView==='grid')return viewBar()+'<div class="ggrid">'+list.map(prodTile).join('')+'</div>';return viewBar()+list.map(prodCard).join('');}
function examCard(){const ds=(S.exam_date||'').trim();if(!ds)return '';const d=new Date(ds+'T00:00:00');if(isNaN(d.getTime()))return '';
  const now=new Date();now.setHours(0,0,0,0);const days=Math.round((d-now)/86400000);if(days<0)return '';
  const lbl=esc(S.exam_label||'الامتحان');let dt='';try{dt=d.toLocaleDateString('ar-EG-u-nu-latn',{weekday:'long',day:'numeric',month:'long',year:'numeric'});}catch(e){dt=ds;}
  const unit=days===0?'اليوم':(days===1?'يوم':(days===2?'يومين':(days<=10?'أيام':'يوم')));
  const head=days===0?(lbl+' اليوم، بالتوفيق!'):(days===1?'باقي يوم واحد على '+lbl:(days===2?'باقي يومين على '+lbl:'باقي '+days+' '+unit+' على '+lbl));
  const pct=Math.max(4,Math.min(100,Math.round(100-days/120*100)));
  return '<div class="examX"><div class="exN">'+(days===0?'<b>!</b>':'<b>'+days+'</b>')+'<small>'+unit+'</small></div><div class="exT"><b>'+head+'</b><span>'+ic('clock')+esc(dt)+'</span></div></div>';}

/* ===== v3.4: حد المشاركة ===== */
const LOCK_SVG='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>';
const UNLOCK_SVG='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/></svg>';
const WA_SVG='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.1.1.3 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.6-.1 1.3z"/></svg>';
const TG_SVG='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.4 4.3 18.3 19c-.2 1-.9 1.3-1.7.8l-4.7-3.5-2.3 2.2c-.3.3-.5.5-1 .5l.3-4.8 8.8-8c.4-.3-.1-.5-.6-.2L6.2 12.8l-4.6-1.4c-1-.3-1-1 .2-1.5L20 3c.8-.3 1.6.2 1.4 1.3z"/></svg>';
function fBase(file){try{return decodeURIComponent(String(file||'').split('/').pop());}catch(e){return String(file||'').split('/').pop();}}
function shInfo(file){return (window.TJ_SHARE||{})[fBase(file)]||null;}
function shareBadge(p){return '';}   /* v4.4: ملغى — المنصة مفتوحة بالكامل */
function shareChip(p){return '';}
function tjDl(ev,file,id){   /* v4.4: تحميل مباشر للكل بدون دخول أو حد مشاركة */
  if(id)try{markDone(id);}catch(e){}return true;}
let _shF=null,_shT=null,_shJ=null;
function shEl(){let o=document.getElementById('shOv');if(o)return o;o=document.createElement('div');o.id='shOv';o.className='shOv';
  o.innerHTML='<div class="shBox"><div class="shGrab"></div><div class="shLock" id="shLk">'+LOCK_SVG+'</div><h3 id="shT">لازم تشارك حتى تحمّل!</h3><p id="shP"></p>'+
  '<div class="shNum" id="shN"></div><div class="shBar"><i id="shBi"></i></div>'+
  '<div id="shAct"><div class="shLink"><span id="shL"></span><button type="button" onclick="shCopy()" id="shCp">نسخ</button></div>'+
  '<div class="shBtns"><a class="shWA" id="shWA" target="_blank" rel="noopener">'+WA_SVG+'واتساب</a><a class="shTG" id="shTG" target="_blank" rel="noopener">'+TG_SVG+'تيليجرام</a></div>'+
  '<button type="button" class="shMore" id="shMore" onclick="shNative()">مشاركة بطريقة ثانية</button></div>'+
  '<a class="shGo" id="shGo" style="display:none">'+ic('download')+'حمّل الملف هلّق</a><button type="button" class="shX" onclick="closeShare()">إغلاق</button></div>';
  o.addEventListener('click',function(e){if(e.target===o)closeShare();});document.body.appendChild(o);return o;}
function shPaint(j){_shJ=j;const used=Math.min(j.used||0,j.cap||0),cap=j.cap||0,left=Math.max(0,cap-used);
  $('#shN').innerHTML='<b>'+used+'</b> من <b>'+cap+'</b>';$('#shBi').style.width=(cap?Math.round(100*used/cap):100)+'%';
  const ok=!!j.ok;$('#shLk').className='shLock'+(ok?' ok':'');$('#shLk').innerHTML=ok?UNLOCK_SVG:LOCK_SVG;
  $('#shT').textContent=ok?'انفتح التحميل!':'لازم تشارك حتى تحمّل!';
  $('#shP').innerHTML=ok?'كمّلت المشاركات، ملف «'+esc(j.label||'')+'» صار إلك.':'ملف «'+esc(j.label||'')+'» حد المشاركة تبعه <b>'+cap+'</b>. ابعت رابطك لأصحابك، وكل واحد بيفتحه وبيسجّل دخول بجوجل بينحسبلك مرة وحدة. باقيلك <b>'+left+'</b>.';
  $('#shAct').style.display=ok?'none':'';const go=$('#shGo');go.style.display=ok?'flex':'none';go.href=j.get||'#';
  if(!ok&&j.link){$('#shL').textContent=j.link;$('#shWA').href='https://wa.me/?text='+encodeURIComponent(j.text||j.link);
    $('#shTG').href='https://t.me/share/url?url='+encodeURIComponent(j.link)+'&text='+encodeURIComponent('ساعدني أفتح ملف «'+(j.label||'')+'» على منصة توجيهي');
    $('#shMore').style.display=navigator.share?'':'none';}
  if(ok&&window.TJ_SHARE&&_shF){const s=TJ_SHARE[_shF]||{};s.open=true;s.used=cap;s.cap=cap;TJ_SHARE[_shF]=s;}}
function shLoad(){if(!_shF)return Promise.resolve();return fetch('/api/my_share?f='+encodeURIComponent(_shF),{credentials:'same-origin'}).then(r=>r.json()).then(function(j){
  if(j.login){closeShare();if(window.tjShowGate)tjShowGate();return;}if(j.error){toast('الملف مش موجود');closeShare();return;}
  const was=_shJ&&_shJ.ok;shPaint(j);if(j.ok&&!was&&_shJ)try{navigator.vibrate&&navigator.vibrate(120);}catch(e){}
  if(window.TJ_SHARE&&!j.ok){const s=TJ_SHARE[_shF]||{};s.used=j.used;s.cap=j.cap;TJ_SHARE[_shF]=s;}}).catch(function(){});}
function openShare(file){_shF=fBase(file);_shJ=null;const o=shEl();o.classList.add('on');document.documentElement.style.overflow='hidden';
  $('#shN').innerHTML='';$('#shP').textContent='لحظة…';$('#shAct').style.display='none';$('#shGo').style.display='none';
  const t=$('#shT');t.classList.remove('shk');void t.offsetWidth;t.classList.add('shk');
  shLoad();clearInterval(_shT);_shT=setInterval(shLoad,6000);}
function closeShare(){const o=document.getElementById('shOv');if(o)o.classList.remove('on');document.documentElement.style.overflow='';clearInterval(_shT);_shT=null;_shF=null;
  try{if(_shJ&&_shJ.ok&&typeof _refresh==='function'){const y=window.scrollY;_refresh();window.scrollTo(0,y);}}catch(e){}}
function shCopy(){const l=(_shJ||{}).link||'';(navigator.clipboard?navigator.clipboard.writeText(l):Promise.reject()).then(function(){$('#shCp').textContent='انسخ ✓';toast('تم نسخ رابطك');}).catch(function(){prompt('انسخ الرابط:',l);});}
function shNative(){const j=_shJ||{};if(navigator.share)navigator.share({title:'توجيهي',text:j.text||'',url:j.link}).catch(function(){});}
function shareFile(file,name){if(window.TJ_USER){openShare(file);return;}const url=location.origin+file;if(navigator.share){navigator.share({title:name,url:url}).catch(()=>{});}else{try{navigator.clipboard.writeText(url);toast('تم نسخ الرابط');}catch(e){prompt('انسخ الرابط:',url);}}}
function nrm(s){return String(s||'').toLowerCase().replace(/[ً-ْـ]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/\s+/g,' ').trim();}
function clearSearch(){const i=$('#searchInp');if(i){i.value='';i.focus();}doSearch('');}
function doSearch(q){q=(q||'').trim();const box=$('#searchRes'),bar=$('#searchBar');if(bar)bar.classList.toggle('has',!!q);if(!box)return;
  if(!q){box.innerHTML='';box.classList.remove('on');return;}
  const words=nrm(q).split(' ').filter(Boolean);const hit=s=>{const t=nrm(s);return words.every(w=>t.indexOf(w)>=0);};
  const cats=DB.categories||[],gs=grps(),cn=id=>(cats.find(c=>c.id===id)||{}).name||'',gn=id=>(gs.find(g=>g.id===id)||{}).name||'';
  const rC=cats.filter(c=>hit(c.name));
  const rG=gs.filter(g=>hit(g.name+' '+cn(g.cat_id)));
  const rP=prods().filter(p=>hit((p.name||'')+' '+(p.descr||'')+' '+cn(p.cat_id)+' '+gn(p.group_id)));
  const rE=(DB.exams||[]).filter(e=>hit((e.title||e.name||'')+' '+(e.subject||'')));
  const n=rC.length+rG.length+rP.length+rE.length;
  const row=(icn,t,sub,on)=>'<div class="srRow" onclick="'+on+'"><span class="si">'+ic(icn)+'</span><div class="st"><b>'+esc(t)+'</b>'+(sub?'<small>'+esc(sub)+'</small>':'')+'</div><span class="jgo">'+ic('back')+'</span></div>';
  let h='<div class="srHead"><span>'+(n?'النتائج: '+n:'')+'</span></div>';
  if(!n)h='<div class="empty">ما لقينا شي لـ «'+esc(q)+'». جرّب كلمة ثانية أو اسم المادة.</div>';
  if(rC.length)h+='<div class="srSec">المواد</div>'+rC.map(c=>row('grad',c.name,(filesInCat(c.id).length)+' ملف','openCat('+c.id+')')).join('');
  if(rG.length)h+='<div class="srSec">الوحدات والمجموعات</div>'+rG.map(g=>row('folder',g.name,cn(g.cat_id),'openGroup('+g.id+')')).join('');
  if(rP.length)h+='<div class="srSec">الملفات</div>'+rP.slice(0,40).map(p=>{const path=[cn(p.cat_id),gn(p.group_id)].filter(Boolean).join(' › ');return prodCard(p)+(path?'<div class="srPath">'+esc(path)+'</div>':'');}).join('');
  if(rE.length)h+='<div class="srSec">الامتحانات</div><div class="exGrid">'+rE.map(examTile).join('')+'</div>';
  box.classList.add('on');box.innerHTML=h;_refresh=()=>doSearch(($('#searchInp')||{}).value||q);}
let _curView='home',_refresh=null;
function tjGoAsk(){ try{openNebras();}catch(e){} setTimeout(function(){try{nbAskOpen();}catch(e){}},60); }
function tjAskHero(){
  return '<div class="askHero" onclick="tjGoAsk()"><span class="ahOrb"></span>'
    +'<div class="ahTx"><b>اسأل فطن</b><small>مساعدك الذكي — اسأله أي سؤال بأي مادة، وبيشرحلك خطوة بخطوة.</small></div>'
    +'<div class="ahBar"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg><span>اسألني أي شي عن دراستك…</span><em>اسأل</em></div></div>';
}
function tjCountdown(){
  const d=String(S.exam_date||'').trim(); if(!d) return '';
  const t=Date.parse(d.replace(/\//g,'-')); if(isNaN(t)) return '';
  const days=Math.ceil((t-Date.now())/86400000); if(days<0) return '';
  const lab=esc(String(S.exam_label||'').trim()||'التوجيهي');
  const head=days===0?('اليوم يوم '+lab+'!'):(days+' يوم باقي على '+lab);
  return '<div class="cdStrip"><span class="cdN">'+days+'</span><div class="cdTx"><b>'+head+'</b><small>استغل وقتك — كل مادة بتفرق</small></div><span class="cdIc"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span></div>';
}
function homeHTML(){
  const cats=DB.categories||[];
  const g=cats.map((c,i)=>catCover(c,i)).join('');
  const latest=prods().filter(p=>p.file).slice().sort((a,b)=>b.id-a.id).slice(0,4);
  const latestH=latest.length?secHead('clock','أحدث الإضافات',null)+latest.map(prodCard).join(''):'';
  const exams=DB.exams||[];
  const exH=exams.length?secHead('exam','امتحانات إلكترونية',exams.length,'امتحان')+'<div class="exGrid">'+exams.slice(0,3).map(examTile).join('')+'</div>'+(exams.length>3?'<div class="moreBtn" onclick="openExams()">كل الامتحانات ('+exams.length+')</div>':''):'';
  const U=window.TJ_USER,first=(U&&U.name?String(U.name).trim().split(/\s+/)[0]:'');
  const greet='<div class="greet"><b>'+(first?'أهلاً '+esc(first):'أهلاً بك في '+esc(S.store_name||'Tawjihi'))+'</b><span>'+(first?'شو بدك تدرس اليوم؟ كل موادك وملفاتك بمكان واحد.':'كل موادك وملفاتك بمكان واحد.')+'</span></div>';
  return greet+tjAskHero()+tjCountdown()+caroHTML()+joinCard()+examCard()+
    '<div class="searchBar" id="searchBar">'+ic('search')+'<input id="searchInp" type="text" enterkeyhint="search" autocomplete="off" placeholder="ابحث عن مادة، ملف، أو امتحان..." oninput="doSearch(this.value)"><button class="sx" type="button" aria-label="مسح البحث" onclick="clearSearch()">✕</button></div><div id="searchRes"></div>'+
    secHead('grid','المواد الدراسية',cats.length,'مادة')+
    (cats.length?'<div class="grid">'+g+'</div>':'<div class="empty">ما في مواد بعد — ضيفها من لوحة التحكم.</div>')+exH+latestH;
}
function favView(){const ids=favs();const ps=prods().filter(p=>ids.indexOf(p.id)>=0);return secHead('heart','المفضّلة',ps.length,'ملف')+(ps.length?renderFiles(ps):'<div class="empty">ما في ملفات بالمفضّلة بعد — اضغط القلب على أي ملف.</div>');}
function catView(id){
  const c=(DB.categories||[]).find(x=>x.id===id)||{};
  const gs=groupsInCat(id);
  const direct=filesInCat(id).filter(p=>!p.group_id);
  let body='';
  if(gs.length)body+='<div class="grid">'+gs.map(g=>tile('openGroup('+g.id+')',grpIcon(g),g.name,prods().filter(p=>p.group_id===g.id).length+' ملف')).join('')+'</div>';
  if(direct.length)body+=(gs.length?secHead('file','ملفات عامة',null):'')+renderFiles(direct);
  if(!gs.length&&!direct.length)body='<div class="empty">ما في محتوى بهالقسم بعد.</div>';
  return '<div class="back" onclick="goHome()">'+ic('back')+'رجوع للأقسام</div>'+secHead('book',c.name||'',gs.length?gs.length:direct.length,gs.length?'مجموعة':'ملف')+body;
}
function groupView(id){
  const g=grps().find(x=>x.id===id)||{};
  const c=(DB.categories||[]).find(x=>x.id===g.cat_id)||{};
  const ps=prods().filter(p=>p.group_id===id);
  return '<div class="back" onclick="openCat('+(g.cat_id||0)+')">'+ic('back')+'رجوع لـ '+esc(c.name||'القسم')+'</div>'+secHead('folder',g.name||'',ps.length,'ملف')+(ps.length?renderFiles(ps):'<div class="empty">ما في ملفات بهالمجموعة بعد.</div>');
}
function render(html,isHome,view){if(window._tjBooted){const sb=document.getElementById('seoBlk');if(sb)sb.remove();}$('#view').innerHTML=html;_curView=view||(isHome?'home':'cat');$('#nvHome').classList.toggle('on',!!isHome);const nf=$('#nvFav');if(nf)nf.classList.toggle('on',_curView==='fav');const ne=$('#nvExam');if(ne)ne.classList.toggle('on',_curView==='exams');if(isHome){caroGo(0);caroStart();}else clearInterval(caroTimer);window.scrollTo(0,0);}
function goHome(){_refresh=()=>render(homeHTML(),true,'home');flashSplash(_refresh)}
function openCat(id){_refresh=()=>render(catView(id),false,'cat');flashSplash(_refresh)}
function openGroup(id){_refresh=()=>render(groupView(id),false,'group');flashSplash(_refresh)}
function openFavs(){_refresh=()=>render(favView(),false,'fav');flashSplash(_refresh)}
function orderWA(name){window.open('https://wa.me/'+WA+'?text='+encodeURIComponent('مرحبا، بدي أستفسر عن: '+name+' (من '+(S.store_name||'الموقع')+')'),'_blank')}

/* ===== الامتحانات الإلكترونية ===== */
function _shuf(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function examBest(id){try{const v=localStorage.getItem('tj_exam_'+id);return v==null?null:parseInt(v);}catch(e){return null;}}
function examSetBest(id,p){try{const c=examBest(id);if(c==null||p>c)localStorage.setItem('tj_exam_'+id,String(p));}catch(e){}}
function examTile(e){
  const best=examBest(e.id);
  const meta=[(e.subject?esc(e.subject):''),((e.qcount||e.count||0)+' سؤال'),(+e.time_limit?e.time_limit+' دقيقة':'')].filter(Boolean).join(' · ');
  const badge=best!=null?'<span class="exBest">'+ic('trophy')+'أفضل: '+best+'%</span>':'';
  return '<div class="exCard" onclick="openExam('+e.id+')"><div class="exIco">'+ic('exam')+'</div><div class="exInfo"><b>'+esc(e.name)+'</b><span>'+meta+'</span>'+badge+'</div><i class="exGo">'+ic('back')+'</i></div>';
}
function examsHTML(){
  const ex=DB.exams||[];
  return secHead('exam','الامتحانات الإلكترونية',ex.length,'امتحان')+
    (ex.length?'<div class="exGrid">'+ex.map(examTile).join('')+'</div>':'<div class="empty">ما في امتحانات بعد — ضيفها من لوحة التحكم.</div>');
}
/* ===== فطن AI ===== */
let NB={books:[],book:null,att:null,ans:{}};
async function nbApi(url,body){
  try{const r=await fetch(url,{method:body?'POST':'GET',headers:{'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});
    return await r.json().catch(()=>({ok:false,msg:'خطأ في الرد من السيرفر'}));
  }catch(e){return {ok:false,msg:'تعذّر الاتصال، تأكد من النت وجرّب مرة ثانية.'}}
}
function nbTop(back){return '<div class="nbTop"><button onclick="'+back+'">→ رجوع</button></div>'}
function openNebras(){_refresh=()=>nbHome();flashSplash(_refresh);}
async function nbHome(){
  const hero='<div class="nbHero"><img class="nbLogo" src="'+esc(S.nebras_img||'/assets/fatan.png')+'" alt="فطن"><h2>أهلاً، أنا فطن</h2><p>مساعدك الذكي في التوجيهي. اختار المادة اللي بدك تدرسها.</p></div>';
  render(hero+'<div class="nbCard">جاري تحميل المواد…</div>',false,'nebras');
  const j=await nbApi('/api/nebras/books');
  NB.books=j.books||[];
  const askCard='<button class="nbBtn" style="margin-bottom:10px" onclick="nbAskOpen()">اسأل فطن أي سؤال</button>';
  const upCard='<button class="nbBtn ghost" style="margin-bottom:14px" onclick="nbUploadSetup()">ارفع ملفك PDF واعمل امتحان منه</button>';
  if(!NB.books.length){render(hero+askCard+upCard+'<div class="nbCard">ما في مواد جاهزة حالياً — اسأل فطن مباشرة أو ارفع ملفك وتعمل امتحان منه.</div>',false,'nebras');return;}
  render(hero+askCard+upCard+'<div class="nbSec">المواد</div><div class="nbGrid">'+NB.books.map(b=>
    '<button class="nbBook" onclick="nbBook('+b.id+')"><b>'+esc(b.subject||b.title)+'</b><span>'+esc(b.title)+(b.pages?' · '+b.pages+' صفحة':'')+'</span></button>').join('')+'</div>',false,'nebras');
}
function nbUploadSetup(){
  render(nbTop('nbHome()')+'<div class="nbCard"><h3 style="margin:0 0 10px">امتحان من ملفك</h3>'+
    '<p class="nbWhy" style="margin:0 0 12px">ارفع ملف PDF (ملخص، فصل، أو أي مادة توجيهي) وفطن بيقرأه ويطلّعلك امتحان منه. الملف بينمسح بعد التوليد.</p>'+
    '<label class="nbField">الملف (PDF)<input id="nbFile" type="file" accept="application/pdf,.pdf"></label>'+
    '<div class="nbField">عدد الأسئلة<div class="nbChoices" id="nbUCount"><button class="on" data-n="10">10</button><button data-n="20">20</button><button data-n="50">50</button></div></div>'+
    '<div id="nbUMsg"></div><button class="nbBtn" id="nbUGo" onclick="nbUploadStart()">ابدأ الامتحان</button></div>',false,'nebras');
  document.querySelectorAll('#nbUCount button').forEach(b=>b.onclick=()=>{document.querySelectorAll('#nbUCount button').forEach(x=>x.classList.remove('on'));b.classList.add('on');});
}
async function nbUploadStart(){
  const fi=$('#nbFile'), msg=$('#nbUMsg'); if(msg)msg.innerHTML='';
  if(!fi||!fi.files||!fi.files[0]){if(msg)msg.innerHTML='<div class="nbMsg">اختر ملف PDF أول.</div>';return;}
  const n=+document.querySelector('#nbUCount .on').dataset.n;
  const btn=$('#nbUGo'); btn.disabled=true; btn.textContent='فطن يقرأ ملفك ويحضّر…';
  const fd=new FormData(); fd.append('file',fi.files[0]); fd.append('count',n);
  let j; try{ j=await (await fetch('/api/nebras/upload-exam',{method:'POST',body:fd})).json(); }catch(e){ j={ok:false,msg:'تعذّر الرفع، تأكد من النت وجرّب مرة ثانية.'}; }
  if(!j.ok){btn.disabled=false;btn.textContent='ابدأ الامتحان';if(msg)msg.innerHTML='<div class="nbMsg">'+esc(j.msg||'تعذّر البدء')+'</div>';return;}
  NB.book=null; NB.att=j; NB.ans={};
  nbRenderQuestions();
}

/* ===== اسأل فطن: محادثة حرة ===== */
function nbFmt(t){return esc(t).replace(/\n/g,'<br>');}
// أيقونات SVG (عائلة واحدة، سماكة ثابتة)
var NBIC={
 copy:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>',
 regen:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 2v6h6"/><path d="M21 12A9 9 0 0 0 6 5.3L3 8"/><path d="M21 22v-6h-6"/><path d="M3 12a9 9 0 0 0 15 6.7l3-2.7"/></svg>',
 send:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"/><path d="m22 2-7 20-4-9-9-4 20-7z"/></svg>',
 user:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>',
 book:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
 target:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3"/></svg>',
 list:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>',
 chat:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 arr:'<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 7 7 17M7 7h10v10"/></svg>'};
function nbAskOpen(){ if(!NB.chat)NB.chat=[]; nbAskRender(false); }
function nbSugCard(ic,t,s,starter){
  return '<button onclick="nbAskSug('+JSON.stringify(starter)+')"><span class="sarr">'+NBIC.arr+'</span>'+
    '<span class="si">'+NBIC[ic]+'</span><b>'+t+'</b><small>'+s+'</small></button>';
}
function nbAskRender(typing){
  const logo=esc(S.nebras_img||'/assets/fatan.png');
  let body;
  if(NB.chat&&NB.chat.length){
    body = NB.chat.map((m,i)=>{
      if(m.role==='user') return '<div class="msg mu"><span class="ua">'+NBIC.user+'</span><div class="mb">'+nbFmt(m.text)+'</div></div>';
      const last = (i===NB.chat.length-1);
      const acts='<div class="mact"><button title="نسخ" onclick="nbAskCopy('+i+')">'+NBIC.copy+'</button>'+
                 (last?'<button title="إعادة التوليد" onclick="nbAskRegen()">'+NBIC.regen+'</button>':'')+'</div>';
      return '<div class="msg mb2"><img class="ma" src="'+logo+'"><div class="bubble"><div class="bb">'+nbFmt(m.text)+'</div>'+acts+'</div></div>';
    }).join('');
  }else{
    body='<div class="askHi"><div class="askOrb"></div><h2>أهلاً فيك</h2><p>أنا فطن — كيف بقدر أساعدك بدراستك اليوم؟</p></div>'+
      '<div class="askSug">'+
        nbSugCard('book','اشرح لي درس','فطن بيشرح أي درس خطوة بخطوة','اشرحلي درس ')+
        nbSugCard('target','أسئلة للتدرّب','احصل على أسئلة على أي وحدة','اعطيني ٥ أسئلة تدريب على ')+
        nbSugCard('list','لخّص لي','تلخيص سريع لأي درس','لخّصلي ')+
        nbSugCard('chat','اسأل أي سؤال','اكتب سؤالك واحصل على جواب فوري','')+
      '</div>';
  }
  if(typing) body+='<div class="msg mb2"><img class="ma" src="'+logo+'"><div class="bubble"><div class="bb typing"><span></span><span></span><span></span></div></div></div>';
  render(nbTop('nbHome()')+'<div class="askWrap" id="askWrap">'+body+'</div>'+
    '<div class="askIn"><div class="askField"><input id="askMsg" placeholder="اسألني أي شي عن دراستك…" onkeydown="if(event.key===\'Enter\'){event.preventDefault();nbAskSend();}"></div>'+
    '<button class="askSnd" id="askGo" onclick="nbAskSend()" aria-label="إرسال">'+NBIC.send+'</button></div>',false,'nebras');
  const w=document.getElementById('askWrap'); if(w) w.scrollTop=w.scrollHeight;
  const mi=document.getElementById('askMsg'); if(mi&&!typing) mi.focus();
}
function nbAskSug(starter){
  const mi=document.getElementById('askMsg'); if(!mi) return;
  mi.value=starter||''; mi.focus();
  try{mi.setSelectionRange(mi.value.length,mi.value.length);}catch(e){}
}
function nbAskCopy(i){
  if(!NB.chat||!NB.chat[i]) return;
  const t=NB.chat[i].text||'';
  if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(t).then(()=>toast&&toast('تم النسخ')).catch(()=>{}); }
  else{ try{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();if(window.toast)toast('تم النسخ');}catch(e){} }
}
async function nbAskRegen(){
  if(!NB.chat||!NB.chat.length) return;
  if(NB.chat[NB.chat.length-1].role!=='user') NB.chat.pop(); // شيل رد فطن الأخير
  const lastU=[...NB.chat].reverse().find(m=>m.role==='user'); if(!lastU) return;
  await nbAskCall(lastU.text);
}
async function nbAskSend(){
  const mi=document.getElementById('askMsg'); if(!mi) return;
  const t=(mi.value||'').trim(); if(!t) return;
  if(!NB.chat)NB.chat=[];
  NB.chat.push({role:'user',text:t});
  await nbAskCall(t);
}
async function nbAskCall(t){
  nbAskRender(true);
  // التاريخ = كل الرسائل قبل آخر رسالة مستخدم (اللي عم نبعتها)
  let li=-1; for(let k=NB.chat.length-1;k>=0;k--){ if(NB.chat[k].role==='user'){li=k;break;} }
  const hist = li>0 ? NB.chat.slice(0,li) : [];
  let j; try{
    j=await (await fetch('/api/nebras/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:t,history:hist})})).json();
  }catch(e){ j={ok:false,msg:'تعذّر الاتصال، جرّب مرة ثانية.'}; }
  NB.chat.push({role:'bot',text:(j&&j.ok)?j.answer:((j&&j.msg)||'تعذّر الرد.')});
  nbAskRender(false);
}
function nbBook(id){
  NB.book=NB.books.find(b=>b.id===id);if(!NB.book)return nbHome();
  render(nbTop('nbHome()')+'<div class="nbCard"><h3 style="margin:0 0 4px">'+esc(NB.book.subject||NB.book.title)+'</h3><p class="nbWhy" style="margin:0 0 14px">'+esc(NB.book.title)+' · '+NB.book.pages+' صفحة</p>'+
    '<div style="display:grid;gap:10px"><button class="nbBtn" onclick="nbExamSetup()">امتحان جديد</button><button class="nbBtn ghost" onclick="nbHomeworkForm()">حلّ واجب</button></div></div>',false,'nebras');
}
function nbFullBook(){const f=$('#nbFrom'),t=$('#nbTo');if(f&&t){f.value=1;t.value=NB.book.pages;}}
function nbExamSetup(){
  const n=NB.book.pages;
  render(nbTop('nbBook('+NB.book.id+')')+'<div class="nbCard"><h3 style="margin:0 0 12px">إعداد الامتحان</h3>'+
    '<div class="nbRow"><label class="nbField">من صفحة<input id="nbFrom" type="number" min="1" max="'+n+'" value="1"></label><label class="nbField">إلى صفحة<input id="nbTo" type="number" min="1" max="'+n+'" value="'+Math.min(3,n)+'"></label></div>'+
    '<div class="nbField">عدد الأسئلة<div class="nbChoices" id="nbCount"><button class="on" data-n="10">10</button><button data-n="20">20</button><button data-n="50">50</button></div></div>'+
    '<p class="nbWhy">كل امتحان أسئلته جديدة، وفطن بيقرأ كل الصفحات اللي تختارها. تقدر تختار الكتاب كامل.</p><button class="nbBtn ghost" style="margin-bottom:12px" onclick="nbFullBook()">الكتاب كامل (' + n + ' صفحة)</button>'+
    '<div id="nbMsg"></div><button class="nbBtn" id="nbGo" onclick="nbStartExam()">ابدأ الامتحان</button></div>',false,'nebras');
  document.querySelectorAll('#nbCount button').forEach(b=>b.onclick=()=>{document.querySelectorAll('#nbCount button').forEach(x=>x.classList.remove('on'));b.classList.add('on');});
}
async function nbStartExam(){
  const from=+$('#nbFrom').value, to=+$('#nbTo').value, n=+document.querySelector('#nbCount .on').dataset.n;
  const msg=$('#nbMsg'); msg.innerHTML='';
  if(!from||!to||from>to){msg.innerHTML='<div class="nbMsg">تأكد إن رقم "من" أصغر من "إلى".</div>';return;}
  if(to-from+1>250){msg.innerHTML='<div class="nbMsg">الحد الأقصى 250 صفحة للامتحان الواحد.</div>';return;}
  const btn=$('#nbGo'); btn.disabled=true; btn.textContent='فطن يحضّر أسئلتك…';
  const j=await nbApi('/api/nebras/exam',{book_id:NB.book.id,from:from,to:to,count:n});
  if(!j.ok){btn.disabled=false;btn.textContent='ابدأ الامتحان';msg.innerHTML='<div class="nbMsg">'+esc(j.msg||'تعذّر البدء')+'</div>';return;}
  NB.att=j; NB.ans={};
  nbRenderQuestions();
}
function nbRenderQuestions(){
  const qs=NB.att.questions;
  const back=NB.book?('nbExamSetup()'):('nbHome()');
  const head=NB.book?(esc(NB.book.subject||'')+' · صفحات '+NB.att.from+'-'+NB.att.to):esc(NB.att.title||'ملفك');
  render(nbTop(back)+'<div class="nbSec">'+head+' · '+qs.length+' سؤال</div>'+
    qs.map((q,qi)=>'<div class="nbQ" data-qi="'+qi+'"><h4>'+(qi+1)+'. '+esc(q.q)+'</h4>'+
      q.options.map((o,oi)=>'<button class="nbOpt" data-qi="'+qi+'" data-oi="'+oi+'" onclick="nbPick('+qi+','+oi+')"><span class="nbL">'+'أبجد'[oi]+'</span><span>'+esc(o)+'</span></button>').join('')+'</div>').join('')+
    '<button class="nbBtn" onclick="nbSubmit()">إنهاء وتصحيح</button>',false,'nebras');
}
function nbPick(qi,oi){
  NB.ans[qi]=oi;
  document.querySelectorAll('.nbOpt[data-qi="'+qi+'"]').forEach(b=>b.classList.toggle('on',+b.dataset.oi===oi));
}
async function nbSubmit(){
  const left=NB.att.questions.length-Object.keys(NB.ans).length;
  if(left>0 && !confirm('باقي '+left+' سؤال بدون إجابة. تبعت التصحيح؟')) return;
  render('<div class="nbCard">فطن يصحّح امتحانك…</div>',false,'nebras');
  const j=await nbApi('/api/nebras/exam/'+NB.att.attempt_id+'/submit',{answers:NB.ans});
  if(!j.ok){render(nbTop(NB.book?('nbBook('+NB.book.id+')'):('nbHome()'))+'<div class="nbCard nbMsg">'+esc(j.msg||'تعذّر التصحيح')+'</div>',false,'nebras');return;}
  nbRenderResult(j);
}
function nbRenderResult(j){
  const L=['أ','ب','ج','د'];
  const weak=(j.weak_topics||[]).length?'<div class="nbSec">نقاط تحتاج مراجعة</div><div class="nbChips">'+j.weak_topics.map(t=>'<span>'+esc(t)+'</span>').join('')+'</div>':'<div class="nbCard">ممتاز، ما في نقاط ضعف واضحة بهالامتحان.</div>';
  const sum=j.summary?'<div class="nbCard"><div class="nbSec">ملخص فطن</div><div class="nbSum">'+esc(j.summary)+'</div></div>':'';
  const rev=j.review.map((r,i)=>'<div class="nbQ"><h4>'+(i+1)+'. '+esc(r.q)+'</h4>'+
    r.options.map((o,oi)=>'<div class="nbOpt '+(oi===r.correct?'ok':(oi===r.your&&!r.ok?'bad':''))+'" style="cursor:default"><span class="nbL">'+L[oi]+'</span><span>'+esc(o)+'</span></div>').join('')+
    (r.ok?'':'<p class="nbWhy">'+esc(r.why||'')+'</p>')+'</div>').join('');
  render(nbTop('nbHome()')+'<div class="nbScore"><b dir="ltr">'+j.score+' / '+j.total+'</b>نسبتك <span dir="ltr">'+j.pct+'%</span></div>'+weak+sum+'<div class="nbSec">مراجعة الأسئلة</div>'+rev+
    '<div style="display:grid;gap:10px">'+(NB.book?'<button class="nbBtn" onclick="nbExamSetup()">امتحان جديد من نفس المادة</button>':'<button class="nbBtn" onclick="nbUploadSetup()">امتحان من ملف ثاني</button>')+'<button class="nbBtn ghost" onclick="nbHome()">مادة ثانية</button></div>',false,'nebras');
}
function nbHomeworkForm(){
  render(nbTop('nbBook('+NB.book.id+')')+'<div class="nbCard"><h3 style="margin:0 0 12px">حلّ واجب</h3>'+
    '<div class="nbRow"><label class="nbField">رقم الصفحة<input id="nbPage" type="number" min="1" max="'+NB.book.pages+'"></label><label class="nbField">رقم السؤال<input id="nbQno" type="number" min="1" max="200"></label></div>'+
    '<p class="nbWhy">اكتب رقم الصفحة ورقم السؤال، وفطن بيفتح الصفحة ويحلّ السؤال خطوة بخطوة.</p>'+
    '<div id="nbMsg"></div><button class="nbBtn" id="nbGo" onclick="nbSolve()">احلّ</button></div><div id="nbOut"></div>',false,'nebras');
}
async function nbSolve(){
  const page=+$('#nbPage').value, qno=+$('#nbQno').value, btn=$('#nbGo'), msg=$('#nbMsg');
  msg.innerHTML='';
  if(!page||!qno){msg.innerHTML='<div class="nbMsg">اكتب رقم الصفحة ورقم السؤال.</div>';return;}
  btn.disabled=true; btn.textContent='فطن يحلّ السؤال…';
  const j=await nbApi('/api/nebras/homework',{book_id:NB.book.id,page:page,qno:qno});
  btn.disabled=false; btn.textContent='احلّ';
  if(!j.ok){msg.innerHTML='<div class="nbMsg">'+esc(j.msg||'تعذّر الحل')+'</div>';return;}
  $('#nbOut').innerHTML='<div class="nbCard">'+(j.found?'<div class="nbSec">السؤال</div><div class="nbSum" style="margin-bottom:12px">'+esc(j.question)+'</div>':'')+'<div class="nbSec">الحل</div><div class="nbSol">'+esc(j.solution)+'</div></div>';
}
function openExams(){_refresh=()=>render(examsHTML(),false,'exams');flashSplash(_refresh);}
let _exam=null,_examAns={},_examTimer=null,_examLeft=0;
function openExam(id){
  fetch('/api/exam/'+id).then(r=>r.json()).then(e=>{if(!e||!e.count){toast('الامتحان فاضي');return;}_exam=e;_examAns={};renderExamIntro();}).catch(()=>toast('تعذّر فتح الامتحان'));
}
let _examPick=0; /* 0 = كل الأسئلة */
function examCountOpts(total){
  const base=[10,20,30,40,50].filter(n=>n<total);
  base.push(total);
  return base;
}
function pickCount(n){_examPick=(n>=_exam.count?0:n);document.querySelectorAll('.exCnt').forEach(b=>b.classList.toggle('on',+b.dataset.n===n));}
function renderExamIntro(){
  const e=_exam,best=examBest(e.id);
  _examPick=0;
  const rows=[['abc',e.count+' سؤال متوفّر'],['timer',(+e.time_limit?e.time_limit+' دقيقة':'بدون وقت محدّد')],['check','النجاح من '+e.pass_mark+'%']];
  if(best!=null)rows.push(['trophy','أفضل نتيجة سابقة: '+best+'%']);
  const meta=rows.map(r=>'<div class="exMeta">'+ic(r[0])+'<span>'+r[1]+'</span></div>').join('');
  let chooser='';
  if(e.count>5){
    const opts=examCountOpts(e.count);
    chooser='<div class="exChoose"><div class="exChLbl">كم سؤال بدك تحل؟</div><div class="exCnts">'+
      opts.map(n=>'<button class="exCnt'+(n===e.count?' on':'')+'" data-n="'+n+'" onclick="pickCount('+n+')">'+(n===e.count?'الكل ('+n+')':n+' سؤال')+'</button>').join('')+'</div></div>';
  }
  const html='<div class="back" onclick="openExams()">'+ic('back')+'رجوع للامتحانات</div>'+
    '<div class="qHero"><div class="qLogo" id="qLogo"></div><div class="qTitle">'+esc(e.name)+'</div>'+
    (e.subject?'<div class="qSub">'+esc(e.subject)+'</div>':'')+(e.descr?'<p class="qDesc">'+esc(e.descr)+'</p>':'')+
    '<div class="exMetas">'+meta+'</div>'+chooser+'<button class="qStart" onclick="startExam()">ابدأ</button></div>';
  render(html,false,'exams');
  setLogo($('#qLogo'));
}
function startExam(){
  const e=_exam;_examAns={};
  let qs=e.questions.slice();
  if(e.shuffle||_examPick)qs=_shuf(qs);           /* عشوائي لو مطلوب أو لو عيّنة جزئية */
  if(_examPick&&_examPick<qs.length)qs=qs.slice(0,_examPick);
  qs.forEach(q=>{let disp=q.opts.map((opt,origIdx)=>({opt,origIdx}));if(e.shuffle)disp=_shuf(disp);q._disp=disp;});
  e._qs=qs;renderExamRun();
  if(+e.time_limit){_examLeft=e.time_limit*60;startExamTimer();}
}
function renderExamRun(){
  const e=_exam;
  const timer=(+e.time_limit)?'<div class="exTimer" id="exTimer"></div>':'';
  const qh=e._qs.map((q,qi)=>{
    const L='ABCDEFGHIJ';
    const opts=q._disp.map((o,k)=>'<button class="exOpt" data-oi="'+o.origIdx+'" onclick="pickAns('+q.id+','+o.origIdx+')"><span class="ol">'+L[k]+'</span><span class="ot" dir="auto">'+esc(o.opt)+'</span></button>').join('');
    return '<div class="exQ" id="exq_'+q.id+'"><div class="qNum"><span dir="ltr">'+(qi+1)+'</span></div><div class="qBub"><div class="exQt" dir="auto">'+esc(q.text)+'</div></div><div class="exOpts">'+opts+'</div></div>';
  }).join('');
  render('<div class="exRun qRun">'+timer+'<div class="exProg" id="exProg"></div>'+qh+'<button class="exSubmit" onclick="submitExam()">'+ic('check')+'تسليم الامتحان</button></div>',false,'exams');
  updateExamProg();
}
function pickAns(qid,idx){_examAns[qid]=idx;const b=document.getElementById('exq_'+qid);if(b)b.querySelectorAll('.exOpt').forEach(x=>x.classList.toggle('sel',+x.dataset.oi===idx));updateExamProg();}
function updateExamProg(){const e=_exam,p=$('#exProg');if(p&&e&&e._qs)p.innerHTML=ic('abc')+'أجبت على '+Object.keys(_examAns).length+' من '+e._qs.length;}
function startExamTimer(){clearInterval(_examTimer);paintTimer();_examTimer=setInterval(()=>{_examLeft--;if(_examLeft<=0){clearInterval(_examTimer);toast('انتهى الوقت!');submitExam();}else paintTimer();},1000);}
function paintTimer(){const t=$('#exTimer');if(!t)return;const m=Math.floor(_examLeft/60),s=_examLeft%60;t.innerHTML=ic('timer')+'<b dir="ltr">'+m+':'+(s<10?'0':'')+s+'</b>';t.classList.toggle('low',_examLeft<=30);}
function submitExam(){
  if(_examTimer){clearInterval(_examTimer);_examTimer=null;}
  const e=_exam;
  fetch('/api/exam/'+e.id+'/submit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({answers:_examAns})})
    .then(r=>r.json()).then(res=>{examSetBest(e.id,res.pct);renderExamResult(res);}).catch(()=>toast('تعذّر التسليم'));
}
function renderExamResult(res){
  const e=_exam,pass=res.passed;
  const ring='<div class="exScore '+(pass?'pass':'fail')+'" style="--p:'+res.pct+'%"><div class="exPct">'+res.pct+'%</div><span dir="ltr">'+res.correct+' / '+res.total+'</span></div>';
  const verdict='<div class="exVerd '+(pass?'pass':'fail')+'">'+ic(pass?'trophy':'xmark')+(pass?'مبروك، نجحت!':'ما وصلت لعلامة النجاح')+'</div>';
  const rev=res.review.map((q,i)=>{
    const opts=q.opts.map((o,oi)=>{
      let cls='exRo';if(oi===q.correct)cls+=' ok';if(oi===q.your&&!q.ok)cls+=' bad';
      const mk=oi===q.correct?ic('check'):(oi===q.your&&!q.ok?ic('xmark'):'');
      return '<div class="'+cls+'">'+(mk||'<i></i>')+'<span>'+esc(o)+'</span></div>';
    }).join('');
    const exp=q.explain?'<div class="exExp">'+ic('star')+'<span>'+esc(q.explain)+'</span></div>':'';
    const head=(q.ok?'<span class="rOk">'+ic('check')+'</span>':'<span class="rBad">'+ic('xmark')+'</span>');
    return '<div class="exRq"><div class="exRqt">'+head+'<b>'+(i+1)+'. '+esc(q.text)+'</b></div><div class="exOpts">'+opts+'</div>'+exp+'</div>';
  }).join('');
  render('<div class="back" onclick="openExams()">'+ic('back')+'رجوع للامتحانات</div><div class="exResult">'+ring+verdict+
    '<button class="exStart" onclick="openExam('+e.id+')">'+ic('timer')+'إعادة المحاولة</button></div>'+
    secHead('abc','مراجعة الأسئلة',res.total,'سؤال')+rev,false,'exams');
}

/* ===== قارئ PDF — فليب-بوك بصور (poppler) يعرض العربي سليم ===== */
$('#rCloseBtn').innerHTML=ic('back');
$('#rDl').innerHTML=ic('download');
$('#rPrev').innerHTML=ic('back')+'السابق';
$('#rNext').innerHTML='التالي'+ic('back','flip');
let _fp=null,_f='',_pages=0,_pg=1,_pw=900;
function loadFlip(){return new Promise((res,rej)=>{if(window.St&&St.PageFlip)return res();const s=document.createElement('script');s.src='/assets/page-flip.js';s.onload=res;s.onerror=rej;document.head.appendChild(s);});}
function pageUrl(n){return '/api/page?f='+encodeURIComponent(_f)+'&p='+n+'&w='+_pw;}
async function openReader(url,name){
  const r=$('#reader');r.classList.add('on');
  $('#rName').textContent=name||'معاينة';$('#rDl').removeAttribute('download');$('#rDl').setAttribute('href','/get/'+encodeURIComponent(fBase(url)));$('#rDl').onclick=function(e){return tjDl(e,url);};
  $('#rStage').innerHTML='<div class="rLoad"><div class="splashRing"></div>جارِ فتح الملف...</div>';$('#rPage').textContent='—';
  _f=url;
  try{
    await loadFlip();
    const ires=await fetch('/api/pdfinfo?f='+encodeURIComponent(url),{credentials:'same-origin'});
    if(ires.status===403&&window.tjShowGate){closeReader();window.tjShowGate();return;}
    const info=await ires.json();
    if(info.error==='poppler_missing') throw 'poppler';
    if(!info.pages) throw 'info';
    _pages=info.pages;
    const probe=new Image();
    await new Promise((ok,no)=>{probe.onload=ok;probe.onerror=no;probe.src=pageUrl(1);});
    buildFlip(probe.naturalHeight/probe.naturalWidth);
  }catch(e){
    const msg=(e==='poppler')?'المعاينة تحتاج poppler على الخادم: شغّل <b>pkg install poppler</b> ثم أعد التشغيل. أو اضغط تحميل.':'تعذّر فتح المعاينة — اضغط تحميل لفتح الملف.';
    $('#rStage').innerHTML='<div class="rLoad">'+msg+'</div>';
  }
}
function buildFlip(ar){
  const stage=$('#rStage');stage.innerHTML='<div id="book"></div>';tjWM(stage);
  const W=Math.min(stage.clientWidth-16,540),H=Math.round(W*(ar||1.414));
  _fp=new St.PageFlip(document.getElementById('book'),{width:W,height:H,size:'fixed',usePortrait:true,showCover:false,mobileScrollSupport:true,drawShadow:true,maxShadowOpacity:.45,flippingTime:650});
  let h='';for(let i=1;i<=_pages;i++)h+='<div class="pg"><img data-src="'+pageUrl(i)+'" alt="'+i+'"></div>';
  document.getElementById('book').innerHTML=h;
  _fp.loadFromHTML(document.querySelectorAll('#book .pg'));
  _fp.on('flip',e=>{_pg=e.data+1;$('#rPage').textContent='صفحة '+_pg+' / '+_pages;lazy(e.data);refreshFlip();try{localStorage.setItem('tj_read_'+_f,_pg)}catch(e2){}});
  _pg=1;$('#rPage').textContent='صفحة 1 / '+_pages;lazy(0);
  let saved=1;try{saved=+localStorage.getItem('tj_read_'+_f)||1}catch(e){}
  if(saved>1&&saved<=_pages){lazy(saved-1);setTimeout(()=>{try{_fp.turnToPage(saved-1)}catch(e){try{_fp.flip(saved-1)}catch(e2){}}},500);}
}
let _upd=null;
function refreshFlip(){if(_upd)clearTimeout(_upd);_upd=setTimeout(()=>{if(_fp){try{_fp.updateFromHtml(document.querySelectorAll('#book .pg'))}catch(e){}}},180);}
function lazy(idx){const im=document.querySelectorAll('#book .pg img');for(let k=Math.max(0,idx-1);k<=Math.min(im.length-1,idx+2);k++){const g=im[k];if(g&&!g.getAttribute('src')&&g.dataset.src){g.onload=refreshFlip;g.src=g.dataset.src;}}}
function rNext(){if(_fp)_fp.flipNext();}
function rPrev(){if(_fp)_fp.flipPrev();}
setTimeout(function(){
  const h=location.hash||'';
  if(h.indexOf('#read=')===0){const nm=decodeURIComponent(h.slice(6));history.replaceState(null,'','/');openReader('/files/'+encodeURIComponent(nm),nm);}
  const rd=document.getElementById('reader');if(rd)rd.addEventListener('contextmenu',function(e){e.preventDefault();});
},0);

/* ===== v3.7: حماية المحتوى ===== */
(function(){
  const editable=t=>t&&t.closest&&t.closest('input,textarea,select,[contenteditable="true"]');
  ['contextmenu','selectstart','dragstart','copy','cut'].forEach(ev=>document.addEventListener(ev,e=>{if(!editable(e.target))e.preventDefault();},{capture:true}));
  document.addEventListener('keydown',e=>{const k=(e.key||'').toLowerCase();
    if((e.ctrlKey||e.metaKey)&&(k==='s'||k==='p'||(k==='c'&&!editable(e.target))||k==='u')){e.preventDefault();}
    if(k==='printscreen')shield(1800);},{capture:true});
  document.addEventListener('keyup',e=>{if((e.key||'').toLowerCase()==='printscreen'){try{navigator.clipboard&&navigator.clipboard.writeText('');}catch(x){}shield(1800);toast('المحتوى محمي');}},{capture:true});
  function wmText(){const u=window.TJ_USER;return (u&&u.email?u.email:'')||(location.host||'tawjihi.lol');}
  function wmHtml(){const t=esc(wmText()+'  ·  '+(location.host||''));let s='';for(let i=0;i<90;i++)s+='<span>'+t+'</span>';return '<div class="wm"><div>'+s+'</div></div><div class="shieldMsg">المحتوى محمي</div>';}
  window.tjWM=function(el){if(!el||el.querySelector(':scope>.wm'))return;el.insertAdjacentHTML('beforeend',wmHtml());};
  let st=null;
  function shield(ms){['reader','zoomOv'].forEach(id=>{const x=document.getElementById(id);if(x)x.classList.add('shield');});clearTimeout(st);if(ms)st=setTimeout(unshield,ms);}
  function unshield(){['reader','zoomOv'].forEach(id=>{const x=document.getElementById(id);if(x)x.classList.remove('shield');});}
  window.tjShield=shield;
  document.addEventListener('visibilitychange',()=>{if(document.hidden)shield();else setTimeout(unshield,350);});
  window.addEventListener('blur',()=>shield());window.addEventListener('focus',()=>setTimeout(unshield,250));
  window.addEventListener('pagehide',()=>shield());
})();
function closeReader(){$('#reader').classList.remove('on');if(_fp){try{_fp.destroy()}catch(e){}_fp=null;}}
/* تكبير */
$('#rZoom').innerHTML=ic('zin');$('#rZoom').onclick=()=>openZoom(_pg);
$('#zClose').innerHTML=ic('back');$('#zOut').innerHTML=ic('zout');$('#zIn').innerHTML=ic('zin');
let _zs=1;
function openZoom(n){$('#zoomOv').classList.add('on');tjWM($('#zStage'));$('#zoomImg').src='/api/page?f='+encodeURIComponent(_f)+'&p='+(n||_pg)+'&w=1500';_zs=1;applyZ();}
function applyZ(){const im=$('#zoomImg');if(im)im.style.width=(100*_zs)+'%';$('#zLvl').textContent=Math.round(_zs*100)+'%';}
function zAdj(d){_zs=Math.min(3,Math.max(1,+(_zs+d*0.4).toFixed(2)));applyZ();}
function closeZoom(){$('#zoomOv').classList.remove('on');}
document.addEventListener('keydown',e=>{if(!$('#reader').classList.contains('on'))return;if(e.key==='ArrowRight')rPrev();if(e.key==='ArrowLeft')rNext();if(e.key==='Escape')closeReader();});

/* إعلانات */
function openAnns(){if(!(DB.announcements||[]).length)return;
  $('#annList').innerHTML=(DB.announcements||[]).map(a=>'<div class="annItem"><b>'+esc(a.title||'')+'</b>'+(a.body?'<p>'+esc(a.body)+'</p>':'')+'</div>').join('');
  $('#annModal').classList.add('on');}
function closeAnns(){$('#annModal').classList.remove('on');try{localStorage.setItem('annSeen','1')}catch(e){}}
/* تواصل */
function supportLink(v){v=(v||'').trim();if(/^https?:\/\//i.test(v))return v;if(/^@/.test(v))return 'https://t.me/'+v.slice(1);const d=v.replace(/[^0-9]/g,'');return d?'https://wa.me/'+d:v;}
function openContact(){
  const sups=DB.supports||[];
  if(!sups.length){if(WA)window.open('https://wa.me/'+WA,'_blank');return;}
  $('#contactH').innerHTML=ic('chat')+'<span>تواصل معنا</span>';
  $('#contactList').innerHTML=sups.map(s=>'<a class="annItem contactItem" href="'+esc(supportLink(s.value))+'" target="_blank" rel="noopener">'+ic('chat')+'<div><b>'+esc(s.label||'تواصل')+'</b><p>'+esc(s.value||'')+'</p></div></a>').join('');
  $('#contactModal').classList.add('on');
}
function closeContact(){$('#contactModal').classList.remove('on');}

function tjRoute(){const r=window.TJ_ROUTE;if(!r||!r.t)return false;
  try{const ok=id=>id&&((r.t==='cat'&&(DB.categories||[]).some(c=>c.id===id))||(DB.groups||[]).some(g=>g.id===id));
    if(r.t==='cat'){_refresh=()=>render(catView(r.id),false,'cat');_refresh();return true;}
    if(r.t==='grp'){_refresh=()=>render(groupView(r.id),false,'group');_refresh();return true;}
    if(r.t==='prod'){const p=prods().find(x=>x.id===r.id);
      if(r.grp&&(DB.groups||[]).some(g=>g.id===r.grp)){_refresh=()=>render(groupView(r.grp),false,'group');}
      else if(r.cat){_refresh=()=>render(catView(r.cat),false,'cat');}else return false;
      _refresh();if(p&&p.file)setTimeout(function(){openReader(p.file,esc(p.name||'').replace(/'/g,''));},700);return true;}
  }catch(e){}return false;}
window.addEventListener('load',()=>{
  const routed=tjRoute();if(!routed)render(homeHTML(),true);window._tjBooted=true;
  applyStoreBg();
  initSound();
  setTimeout(hideSplash,900);
  if(!routed&&(S.intro_enabled||'1')==='1'){let seen=false;try{seen=localStorage.getItem('annSeen')==='1'}catch(e){}if(!seen)setTimeout(openAnns,1150);}
});
if('speechSynthesis' in window){try{speechSynthesis.onvoiceschanged=()=>{};speechSynthesis.getVoices();}catch(e){}}
</script>
</body></html>"""

# ---------------------------------------------------------------- دخول
LOGIN_HTML = r"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>دخول — لوحة التحكم</title>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Cairo,sans-serif;background:
  radial-gradient(600px 400px at 110% -10%,rgba(233,168,39,.3),transparent 60%),
  radial-gradient(500px 420px at -10% 30%,rgba(28,42,82,.9),transparent 60%),#0a1020;
  color:#eaf0ff;display:grid;place-items:center;min-height:100vh}
.card{background:#111a31;border:1px solid rgba(216,228,255,.1);border-radius:24px;padding:30px;width:min(92vw,380px);box-shadow:0 30px 70px -20px rgba(0,0,0,.8);text-align:center}
.lg{width:74px;height:74px;border-radius:20px;margin:0 auto 14px;display:grid;place-items:center;font-weight:800;font-size:24px;color:#122046;background:linear-gradient(145deg,#E9A827,#F4C24A)}
h1{font-size:20px;margin:0 0 4px}.sub{color:#93a0c4;font-size:13px;margin-bottom:20px}
input{width:100%;padding:14px;border-radius:14px;border:1px solid rgba(216,228,255,.12);background:#0a1020;color:#fff;font-size:15px;font-family:inherit;text-align:center;margin-bottom:14px}
button{width:100%;padding:14px;border:none;border-radius:14px;background:linear-gradient(145deg,#E9A827,#F4C24A);color:#122046;font-weight:800;font-size:16px;cursor:pointer;font-family:inherit}
.err{color:#fca5a5;font-size:13px;margin-bottom:12px}
</style></head><body>
<form class="card" method="post" action="/admin/login">
  <div class="lg">T</div><h1>لوحة التحكم</h1><div class="sub">Tawjihi</div>
  <!--ERR-->
  <input type="password" name="pass" placeholder="كلمة السر" autofocus>
  <button type="submit">دخول</button>
</form></body></html>"""

# ---------------------------------------------------------------- أدمن
ADMIN_HTML = r"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>لوحة التحكم — Tawjihi</title>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=Reem+Kufi:wght@600;700&display=swap" rel="stylesheet">
<style>
:root{--brand:#E9A827;--brand2:#F4C24A;--navy:#1C2A52;--onBrand:#122046;--bg:#0a1020;--panel:#111a31;--panel2:#18223d;--line:rgba(216,228,255,.1);--text:#eaf0ff;--muted:#93a0c4}
*{box-sizing:border-box}body{margin:0;font-family:Cairo,sans-serif;background:var(--bg);color:var(--text);padding-bottom:40px}
body.lightAdmin{--bg:#e6edf8;--panel:#e6edf8;--panel2:#e6edf8;--line:transparent;--text:#1e2a4a;--muted:#6b7a99}
.hd{position:sticky;top:0;z-index:10;background:rgba(255,255,255,0.92);border-bottom:1px solid var(--line);padding:14px 16px;display:flex;align-items:center;gap:10px}
.hd b{font-family:"Reem Kufi",sans-serif;font-size:18px}
.hd .out{margin-right:auto;color:var(--muted);font-size:13px;background:var(--panel2);border:1px solid var(--line);padding:7px 12px;border-radius:10px;text-decoration:none}

/* ===== لوحة الإدارة — ستايل أورنتس (نيومورفيزم فاتح) ===== */
:root{--brand:#0E4D43;--brand2:#1C8C7A;--navy:#0E2A6B;--onBrand:#FFFFFF;--bg:#e6edf8;--panel:#e6edf8;--panel2:#e6edf8;--line:transparent;--text:#1e2a4a;--muted:#6b7a99;--neo-out:6px 6px 14px #c3cde0,-6px -6px 14px #ffffff;--neo-sm:3px 3px 7px #c3cde0,-3px -3px 7px #ffffff;--neo-in:inset 4px 4px 9px #c3cde0,inset -4px -4px 9px #ffffff}
body{background:var(--bg);color:var(--text)}
.hd{background:var(--bg);border-bottom:none;box-shadow:0 6px 14px -10px #c3cde0}
.hd b,.secT,.row .bd b,.form h3{color:var(--text)}
.hdTitle{color:var(--brand)}
.menuTog,.hd .out{background:var(--bg);border:none;box-shadow:var(--neo-sm);color:var(--text)}
.side{background:var(--bg);border-left:none;box-shadow:-10px 0 30px -12px rgba(30,42,74,.35)}
.sideHd{border-bottom:none}
.sideHd b{color:var(--text)}.sideHd small{color:var(--muted)}
.sideX{background:var(--bg);border:none;box-shadow:var(--neo-sm)}
.sideGrp{color:var(--muted)}
.side .nav{color:var(--text)}
.side .nav.on{background:linear-gradient(145deg,var(--brand),var(--brand2));color:#fff;box-shadow:0 10px 20px -10px rgba(37,99,235,.7)}
.row{background:var(--bg);border:none;border-radius:20px;box-shadow:var(--neo-out)}
.row .ic{background:var(--bg);box-shadow:var(--neo-in)}
.row .tag{background:rgba(37,99,235,.10);border:none}
.mini{background:var(--bg);border:none;box-shadow:var(--neo-sm);color:var(--text)}
.addBtn{background:var(--bg);border:none;box-shadow:var(--neo-sm);color:var(--brand)}
.ov .form,.form{background:var(--bg);border:none;box-shadow:var(--neo-out)}
.fld input,.fld textarea,.fld select,.optRow .optIn{background:var(--bg);color:var(--text);border:none;box-shadow:var(--neo-in)}
.uprow input[type=color]{background:var(--bg);border:none;box-shadow:var(--neo-sm)}
.upbtn{background:var(--bg);border:none;box-shadow:var(--neo-sm)}
.fbtns .cancel{background:var(--bg);box-shadow:var(--neo-sm);border:none!important}
.save{box-shadow:0 12px 22px -10px rgba(37,99,235,.7)}
.toast{background:var(--navy);border:none}
.fld label{color:var(--muted)}
/* استوديو التصميم */
.uprow input[type=text]{color:var(--text)!important;background:var(--bg);border:none;box-shadow:var(--neo-in);font-family:inherit}
.dBar{display:flex;gap:10px;margin:6px 0 12px}
.dBtn{flex:1;border:none;background:var(--bg);color:var(--text);border-radius:14px;padding:12px 8px;font-weight:800;font-size:14px;cursor:pointer;font-family:inherit;box-shadow:var(--neo-sm)}
.dBtn.pri{background:linear-gradient(145deg,#6aa0ff,#0E4D43);color:#fff;box-shadow:0 10px 20px -10px rgba(37,99,235,.8)}
.dStat{display:flex;align-items:center;justify-content:center;gap:8px;font-size:13px;font-weight:800;color:var(--muted);background:var(--bg);box-shadow:var(--neo-in);border-radius:999px;padding:9px 14px;margin-bottom:14px}
.dDot{width:12px;height:12px;border-radius:50%;display:inline-block}
.dDot.ok{background:#22c55e;box-shadow:0 0 0 4px rgba(34,197,94,.2)}
.dDot.warn{background:#f59e0b;box-shadow:0 0 0 4px rgba(245,158,11,.2)}
.dChips{display:flex;gap:10px;overflow-x:auto;padding:4px 2px 14px;scrollbar-width:none}
.dChip{flex:none;border:none;background:var(--bg);color:var(--text);border-radius:16px;padding:11px 16px;font-weight:800;font-size:13.5px;cursor:pointer;font-family:inherit;box-shadow:var(--neo-sm)}
.dChip.on{background:linear-gradient(145deg,#6aa0ff,#0E4D43);color:#fff;box-shadow:0 10px 18px -10px rgba(37,99,235,.8)}
.dCard{background:var(--bg);border-radius:22px;box-shadow:var(--neo-out);padding:18px;margin-bottom:12px}
.dH{font-weight:900;font-size:17px;color:var(--text);margin-bottom:4px}
.dSub{color:var(--muted);font-size:12.5px;margin:0 0 14px;line-height:1.6}
.pzGrid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.pzC{border:none;background:var(--bg);border-radius:20px;box-shadow:var(--neo-sm);padding:10px;text-align:start;cursor:pointer;font-family:inherit;color:var(--text);display:grid;gap:4px}
.pzC.on{box-shadow:var(--neo-in);outline:2px solid #0E4D43}
.pzC b{font-size:14px;font-weight:800;margin-top:6px}
.pzC small{color:var(--muted);font-size:11.5px;line-height:1.5}
.mpv{background:#fff;border-radius:14px;height:150px;overflow:hidden;padding:10px;display:grid;gap:8px;align-content:start;box-shadow:inset 0 0 0 1px rgba(30,42,74,.06)}
.mpvTop{height:26px;border-radius:9px;display:flex;align-items:center;gap:6px;padding:0 8px}
.mpvTop i{width:12px;height:12px;border-radius:50%}
.mpvTop b{flex:1;height:5px;border-radius:4px;background:rgba(255,255,255,.35)}
.mpvRow{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.mpvRow span{height:50px;border-radius:10px;opacity:.9}
.mpvBtn{height:24px;border-radius:999px}
.swGrid{display:grid;grid-template-columns:repeat(8,1fr);gap:10px;margin-bottom:14px}
.swGrid .sw{width:100%;min-height:38px;border-radius:12px;border:none;cursor:pointer;box-shadow:var(--neo-sm)}
.swGrid .sw.on{outline:3px solid var(--bg);box-shadow:0 0 0 5px #0E4D43}
/* ===== محرّك الاستوديو (متغيّرات أورنتس) ===== */
:root{--surface:var(--panel);--surface2:var(--panel2);--surface3:#d6dfee;--card:var(--panel);--sh1:3px 3px 7px #c3cde0,-3px -3px 7px #fff;--sh2:6px 6px 14px #c3cde0,-6px -6px 14px #fff;--font:Cairo,sans-serif;--accent:var(--brand);--ok:#16a34a;--danger:#e11d48;--r-md:15px;--r-lg:20px;--r-sm:11px;--gl-blur:blur(12px)}
.btn{border:none;border-radius:14px;padding:11px 14px;font-weight:800;font-family:inherit;cursor:pointer;background:var(--bg);color:var(--text);box-shadow:var(--neo-sm)}
.btn.soft{background:var(--bg);color:var(--text)}


/* ===================== v6.10.0: استوديو التصميم ===================== */
.dsWrap{display:grid;gap:14px}

.dsTop{position:sticky;top:76px;z-index:25;display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding:10px 12px;background:rgba(14,77,67,0.94);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow)}

.dsTop .sp{flex:1}

.dsTop .btn{white-space:nowrap}

.dsTop .btn:disabled{opacity:.45;cursor:not-allowed}

.dsStatus{display:inline-flex;align-items:center;gap:7px;font-size:13px;font-weight:700;color:var(--muted);padding:6px 10px;border-radius:99px;background:var(--soft)}

.dsStatus i{width:8px;height:8px;border-radius:50%;background:#16a34a;box-shadow:0 0 0 3px rgba(22,163,74,0.22)}

.dsStatus.draft i{background:#f59e0b;box-shadow:0 0 0 3px rgba(245,158,11,0.25)}

.dsMore{position:relative}

.dsMore summary{list-style:none;cursor:pointer}
.dsMore summary::-webkit-details-marker{display:none}

.dsMoreBox{position:absolute;left:0;top:calc(100% + 6px);z-index:30;min-width:250px;display:grid;padding:6px;background:var(--card);border:1px solid var(--line);border-radius:14px;box-shadow:0 18px 40px -14px rgba(0,0,0,.35)}

.dsMoreBox button{all:unset;cursor:pointer;padding:10px 12px;border-radius:10px;font-size:14px;font-weight:600}

.dsMoreBox button:hover{background:var(--soft)}

.dsGrid{display:grid;grid-template-columns:minmax(0,1fr) 430px;gap:18px;align-items:start}

.dsMain{min-width:0;display:grid;gap:12px}

.dsSide{position:sticky;top:150px;display:grid;gap:10px;justify-items:center;min-width:0}

.dsHint{text-align:center;font-size:12px;margin:0;max-width:380px}

.dsTabs{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding:2px}

.dsTabs::-webkit-scrollbar{display:none}

.dsTabs button{flex:none;display:inline-flex;align-items:center;gap:6px;padding:9px 13px;border-radius:13px;border:1px solid var(--line);background:var(--card);font-weight:700;font-size:13.5px;color:var(--text);cursor:pointer;white-space:nowrap}

.dsTabs button.on{background:var(--brand);border-color:var(--brand);color:#fff;box-shadow:0 10px 20px -12px var(--brand)}

.dsPanel{display:grid;gap:12px}

.dsSec{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;box-shadow:var(--shadow);min-width:0}

.dsSec h4{margin:0 0 4px;font-size:15.5px}

.dsSec>p.muted{margin:0 0 12px;font-size:12.5px}

.dsSec>h4+*:not(p){margin-top:10px}

.dsNote{padding:12px 14px;border-radius:14px;background:#6365d9;border:1px solid #efd1a2;font-size:13.5px}

.dsOpts{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}

.dsOpt{display:inline-flex;align-items:center;gap:8px;padding:9px 13px;border-radius:12px;border:1.5px solid var(--line);background:var(--card);font-weight:700;font-size:13.5px;color:var(--text);cursor:pointer;transition:border-color .15s,background .15s}

.dsOpt:hover{border-color:#a5acf4}

.dsOpt.on{border-color:var(--brand);background:#4f5df5;color:var(--brand)}

.dsOpts.pv .dsOpt{flex-direction:column;padding:10px;min-width:92px;gap:7px}

.dsPv{display:grid;place-items:center;font-style:normal;font-weight:800;font-size:12px;width:76px;height:30px}

.dsPvCard{width:56px;height:44px;position:relative;display:block}
.dsPvCard em{position:absolute;right:7px;bottom:7px;width:22px;height:5px;border-radius:3px}

.dsPvBg{width:76px;height:52px;border-radius:10px;border:1px solid var(--line);display:block}

.dsCols{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px;margin-top:10px}

.dsColor{display:grid;gap:6px;font-size:13px;font-weight:700;color:var(--muted)}

.dsCIn{display:flex;align-items:center;gap:8px;padding:5px;border:1px solid var(--line);border-radius:12px;background:var(--card)}

.dsCIn input[type=color]{width:42px;height:34px;padding:0;border:0;border-radius:9px;background:none;cursor:pointer;flex:none}

.dsCIn input[type=color]::-webkit-color-swatch-wrapper{padding:0}
.dsCIn input[type=color]::-webkit-color-swatch{border:1px solid rgba(0,0,0,.12);border-radius:9px}

.dsCIn input[type=text]{flex:1;min-width:0;border:0;background:none;font-size:14px;padding:4px;height:auto;box-shadow:none;color:var(--text)}

.dsCIn input.bad{color:#dc2626}

.dsSw{display:flex;flex-wrap:wrap;gap:8px}

.dsSw button{width:34px;height:34px;border-radius:11px;border:2px solid var(--card);box-shadow:0 0 0 1px var(--line);cursor:pointer}

.dsSw button.on{box-shadow:0 0 0 2px var(--text);transform:scale(1.08)}

.dsBtns{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}

.dsRange{display:grid;gap:6px;font-size:13px;font-weight:700;color:var(--muted);margin:8px 0}

.dsRange b{color:var(--text)}

.dsRange input{width:100%;accent-color:var(--brand)}

.dsRadPv{display:flex;gap:10px;margin-top:4px}
.dsRadPv i{width:64px;height:40px;background:#4f5df5;border:1.5px solid #adb3f4}

.dsToggle{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:10px 0;font-weight:700;font-size:14px}

.dsToggle small{display:block;font-weight:500;color:var(--muted);font-size:12px;margin-top:2px}

.dsKits{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}

.dsKit{display:grid;gap:6px;text-align:start;padding:8px 8px 11px;border-radius:16px;border:1.5px solid var(--line);background:var(--card);cursor:pointer;color:var(--text);transition:transform .15s,border-color .15s}

.dsKit:hover{transform:translateY(-2px);border-color:#adb3f4}

.dsKit.on{border-color:var(--brand);box-shadow:0 0 0 3px rgba(14,77,67,0.20)}

.dsKit b{font-size:14px;padding:0 4px}
.dsKit small{font-size:11.5px;color:var(--muted);padding:0 4px;line-height:1.4}

.dsMock{position:relative;height:150px;border-radius:11px;overflow:hidden;padding:8px 8px 0;display:grid;grid-template-rows:auto auto 1fr;gap:6px;border:1px solid rgba(0,0,0,.06)}

.dsMockOff{display:grid;place-items:center;background:repeating-linear-gradient(135deg,var(--soft) 0 10px,var(--card) 10px 20px);font-weight:800;color:var(--muted)}

.dsMH{height:18px;border-radius:7px;display:flex;align-items:center;gap:5px;padding:0 5px}
.dsMH b{width:11px;height:11px;border-radius:50%}

.dsMT{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
.dsMT i{min-height:38px}

.dsMP{display:grid;grid-template-columns:1fr 1fr;gap:5px;align-content:start}

.dsMP>div{overflow:hidden;display:grid;gap:3px;padding-bottom:5px}
.dsMP>div i{height:26px}
.dsMP>div em{height:3px;width:70%;margin:0 4px;opacity:.6;border-radius:2px}
.dsMP>div strong{height:5px;width:40%;margin:0 4px;border-radius:2px}

.dsMB{position:absolute;left:10px;right:10px;bottom:30px;height:17px;display:grid;place-items:center;font-size:9px;font-weight:800}

.dsMN{position:absolute;left:8px;right:8px;bottom:5px;height:18px;display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:3px 10px;box-shadow:0 2px 6px rgba(0,0,0,.15)}
.dsMN i{border-radius:6px}

.dsFonts{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px;margin-top:10px}

.dsFont{display:grid;gap:3px;text-align:start;padding:11px 13px;border-radius:13px;border:1.5px solid var(--line);background:var(--card);cursor:pointer;color:var(--text)}

.dsFont b{font-size:16px;font-weight:700;line-height:1.5}
.dsFont small{font-family:var(--font,inherit);font-size:11.5px;color:var(--muted)}

.dsFont.on{border-color:var(--brand);background:#4f5df5}

.dsSecs{display:grid;gap:8px;margin-top:10px}

.dsSecRow{display:flex;align-items:center;gap:10px;padding:9px 11px;border:1px solid var(--line);border-radius:13px;background:var(--card)}

.dsSecRow.off{opacity:.55}

.dsSecName{flex:1;min-width:0;display:grid;gap:5px}
.dsSecName b{font-size:14px}

.dsSecName input{height:34px;font-size:13px;padding:0 10px;border-radius:9px}

.dsCss{width:100%;min-height:220px;font-size:13px;line-height:1.6;border-radius:12px;padding:12px}

.dsVers{display:grid;gap:8px;margin-top:8px}

.dsVer{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding:10px 12px;border:1px solid var(--line);border-radius:13px}

.dsVer>div{flex:1;min-width:160px;display:grid;gap:2px}
.dsVer small{color:var(--muted);font-size:12px}
.dsVer b{display:inline-flex;gap:8px;align-items:center}

.dsVer.cur{border-color:#81c89f;background:#4c61eb}

.dsWarn{display:grid;gap:4px;padding:11px 13px;border-radius:13px;background:#5a59e4;border:1px solid #e7b1b6;color:#b91c1c;font-size:13px;font-weight:700}

.dsOk{padding:10px 13px;border-radius:13px;background:#4a63e7;color:#15803d;font-size:13px;font-weight:700}

[data-theme=dark] .dsWarn{color:#fca5a5}
[data-theme=dark] .dsOk{color:#86efac}

/* الهاتف */
.dsPhoneTools{display:grid;gap:8px;justify-items:center;width:100%}

.dsSeg{display:inline-flex;padding:3px;border-radius:12px;background:var(--soft);gap:3px}

.dsSeg button{all:unset;cursor:pointer;padding:6px 12px;border-radius:9px;font-size:12.5px;font-weight:700;color:var(--muted)}

.dsSeg button.on{background:var(--card);color:var(--text);box-shadow:0 2px 8px -3px rgba(0,0,0,.25)}

.dsPages{display:flex;flex-wrap:wrap;gap:5px;justify-content:center}

.dsPages button{all:unset;cursor:pointer;padding:5px 10px;border-radius:99px;border:1px solid var(--line);font-size:12px;font-weight:700;background:var(--card);color:var(--text)}

.dsPages button.on{background:var(--brand);border-color:var(--brand);color:#fff}

.dsPhone{--sc:1;width:calc(400px*var(--sc));height:800px;position:relative}

.dsPhoneIn{position:absolute;top:0;left:50%;width:400px;height:800px;margin-left:-200px;transform:scale(var(--sc));transform-origin:top center;border-radius:46px;border:10px solid #0d0f14;background:#0d0f14;box-shadow:0 30px 60px -24px rgba(0,0,0,.55),0 0 0 2px #2b2f38;overflow:hidden}

.dsPhoneIn iframe{width:100%;height:100%;border:0;border-radius:36px;background:#fff;display:block}

.dsLoad{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:10px;background:#f4f5f8;color:#666;font-size:13px;font-weight:700;border-radius:36px;transition:opacity .3s}

.dsLoad span{width:30px;height:30px;border-radius:50%;border:3px solid #ddd;border-top-color:var(--brand);animation:dsSpin .8s linear infinite}

.dsPhone.ready .dsLoad,.dsPhoneIn.ready .dsLoad{opacity:0;pointer-events:none}

.dsFull{position:fixed;inset:0;z-index:300;background:#f0f0f3;display:grid;grid-template-rows:auto 1fr;animation:fade .2s}

.dsFull.hidden{display:none}

.dsFullTop{display:flex;align-items:center;gap:8px;padding:10px 12px calc(10px);border-bottom:1px solid var(--line);background:var(--card);flex-wrap:wrap}

.dsFullTop .sp{flex:1}

.dsFullBody{overflow:auto;display:grid;justify-items:center;align-content:start;gap:10px;padding:12px}


/* ===================== v8.2.0: الاعتراضات + أداء الموظفين ===================== */
.dsp8L{display:grid;gap:12px}

.dsp8{border-right:4px solid var(--c,#C2410C)}

.dsp8.s-open{--c:#C2410C}
.dsp8.s-answered{--c:#3B6EA8}
.dsp8.s-closed{--c:#2F855A;opacity:.92}

.dsp8H{display:flex;align-items:center;gap:10px;flex-wrap:wrap}

.dsp8H b{font-size:15.5px}

.dsp8St{font-size:12px;font-weight:700;padding:4px 10px;border-radius:999px;color:var(--c);background:rgba(14,77,67,0.13)}

.dsp8O{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;width:100%;margin:12px 0 6px;padding:10px 12px;border-radius:14px;border:1px solid var(--line);background:var(--soft);color:var(--text);font:inherit;text-align:start;cursor:pointer}

.dsp8O:hover{border-color:var(--brand)}

.dsp8U{font-size:13px;color:var(--muted)}

.dsp8U a{color:var(--brand)}

.dsp8M{margin:10px 0 0;padding:10px 12px;border-radius:12px;background:#575be5;white-space:pre-wrap;line-height:1.7}

.dsp8N,.dsp8R{margin-top:10px;padding:10px 12px;border-radius:12px;background:var(--soft)}

.dsp8N small,.dsp8R small{display:block;color:var(--muted);font-size:12px;margin-bottom:4px}

.dsp8N code{direction:ltr;display:block;word-break:break-all;font-size:13px}

.dsp8R{background:#4d5fee}

.dsp8R p{margin:0;white-space:pre-wrap;line-height:1.7}

.dsp8A{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}

/* v8.5.3: عنوان صغير جوّا قسم بالاستوديو */
.dsSub{font-size:12.5px;font-weight:700;color:var(--muted);margin:8px 2px 6px}

.dsSub:first-child{margin-top:0}
/* ===== تكييف الاستوديو للموبايل ===== */
@media(max-width:1180px){.dsWrap,.dsGrid{grid-template-columns:minmax(0,1fr)!important}.dsGrid>*{min-width:0}.dsTop{left:0;right:0;width:auto}}
html,body{overflow-x:hidden}
/* ===== شريط جانبي (بدل التبويبات فوق) ===== */
.menuTog{width:40px;height:40px;border-radius:11px;display:grid;place-items:center;background:var(--panel2);border:1px solid var(--line);color:var(--text);cursor:pointer;flex:none}
.menuTog svg{width:22px;height:22px}
.hdTitle{font-family:"Reem Kufi",sans-serif;font-size:15px;color:var(--brand)}
.side{position:fixed;inset-block:0;right:0;width:min(82%,272px);background:linear-gradient(185deg,var(--panel),var(--bg));border-left:1px solid var(--line);z-index:60;transform:translateX(110%);transition:transform .25s ease;overflow:auto;padding:16px 12px 30px;display:flex;flex-direction:column}
.side.on{transform:none}
.sideScrim{position:fixed;inset:0;background:rgba(5,8,16,.6);z-index:55;display:none}
.sideScrim.on{display:block}
.sideHd{display:flex;align-items:center;gap:11px;padding:2px 4px 14px;border-bottom:1px solid var(--line);margin-bottom:8px}
.sideHd .slg{width:40px;height:40px;border-radius:12px;background:linear-gradient(145deg,var(--brand),var(--brand2));display:grid;place-items:center;color:var(--onBrand);font-family:"Reem Kufi",sans-serif;font-weight:800;font-size:17px}
.sideHd b{font-family:"Reem Kufi",sans-serif;font-size:17px}.sideHd small{display:block;color:var(--muted);font-size:11px}
.sideX{margin-right:auto;width:34px;height:34px;border-radius:10px;border:1px solid var(--line);background:var(--panel2);color:var(--muted);cursor:pointer;font-size:14px}
.sideGrp{font-size:11px;color:var(--muted);font-weight:800;margin:15px 10px 6px;letter-spacing:.3px;opacity:.8}
.side .nav{display:flex;align-items:center;gap:11px;width:100%;text-align:start;background:none;border:0;color:#c3cbe6;padding:12px;border-radius:12px;font-family:inherit;font-weight:700;font-size:14px;cursor:pointer}
.side .nav .em{font-size:17px;width:22px;text-align:center;flex:none}
.side .nav.on{background:linear-gradient(145deg,var(--brand),var(--brand2));color:var(--onBrand)}
.wrap{max-width:720px;margin:0 auto;padding:6px 16px}
.row{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px;margin-bottom:11px;display:flex;align-items:flex-start;gap:12px}
.row .ic{width:44px;height:44px;border-radius:12px;flex:none;display:grid;place-items:center;background:var(--panel2);color:var(--brand);overflow:hidden}
.row .ic svg{width:22px;height:22px}.row .ic img{width:100%;height:100%;object-fit:cover}
.row .bd{flex:1;min-width:0}.row .bd b{font-size:15px;font-family:"Reem Kufi",sans-serif}
.row .bd p{margin:3px 0 0;color:var(--muted);font-size:12.5px;line-height:1.5;word-break:break-word}
.row .tag{display:inline-block;margin-top:5px;font-size:11px;color:var(--brand);background:rgba(14,77,67,0.14);border:1px solid rgba(14,77,67,0.30);padding:2px 8px;border-radius:8px}
.row .act{display:flex;flex-direction:column;gap:6px}
.mini{border:1px solid var(--line);background:var(--panel2);color:var(--text);border-radius:9px;padding:6px 10px;font-size:12px;cursor:pointer;font-family:inherit}
.mini.del{color:#fca5a5}
.addBtn{width:100%;padding:14px;border:1.5px dashed #9ea4f4;background:rgba(14,77,67,0.09);color:var(--brand);border-radius:14px;font-weight:700;font-size:14px;cursor:pointer;font-family:inherit;margin-bottom:14px}
.secT{font-family:"Reem Kufi",sans-serif;font-size:16px;margin:4px 0 12px}
.off{opacity:.5}
.ov{position:fixed;inset:0;z-index:50;display:none;align-items:flex-end;justify-content:center;background:rgba(5,8,16,.72);}
.ov.on{display:flex}
.form{background:var(--panel);border:1px solid var(--line);border-radius:22px 22px 0 0;width:min(100%,560px);max-height:90vh;overflow:auto;padding:20px}
.form h3{font-family:"Reem Kufi",sans-serif;margin:0 0 14px;font-size:18px}
.fld{margin-bottom:13px}.fld label{display:block;font-size:12.5px;color:var(--muted);margin-bottom:6px;font-weight:600}
.fld input,.fld textarea,.fld select{width:100%;padding:12px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:#fff;font-size:14px;font-family:inherit}
.fld textarea{min-height:80px;resize:vertical}
.uprow{display:flex;gap:8px;align-items:center}.uprow input[type=text]{flex:1}
.uprow input[type=color]{width:52px;height:46px;padding:3px;border-radius:12px;border:1px solid var(--line);background:var(--bg)}
.upbtn{white-space:nowrap;border:1px solid #a5acf4;background:rgba(14,77,67,0.12);color:var(--brand);border-radius:11px;padding:11px 14px;font-weight:700;font-size:13px;cursor:pointer;font-family:inherit}
.fname{font-size:11.5px;color:var(--brand);margin-top:6px;word-break:break-all}
.sw{display:flex;align-items:center;gap:8px}.sw input{width:auto}
.fbtns{display:flex;gap:10px;margin-top:6px}
.fbtns button{flex:1;padding:13px;border:none;border-radius:13px;font-weight:700;font-size:15px;cursor:pointer;font-family:inherit}
.save{background:linear-gradient(145deg,var(--brand),var(--brand2));color:var(--onBrand)}
.cancel{background:var(--panel2);color:var(--muted);border:1px solid var(--line)!important}
.hint{color:var(--muted);font-size:12px;margin:8px 2px}
/* محرّر أسئلة الامتحان */
.qbtn{color:var(--brand);border-color:#a5acf4}
.qback{color:var(--brand);font-weight:700;cursor:pointer;margin-bottom:12px;font-size:14px}
.qHd{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:12px}
.qHd b{font-family:"Reem Kufi",sans-serif;font-size:16px}
.qHd span{color:var(--muted);font-size:12.5px}
.ic.qNo{display:grid;place-items:center;font-weight:800;color:var(--brand);background:rgba(14,77,67,0.14)}
.qLbl{display:block;font-size:12.5px;color:var(--muted);margin:2px 2px 8px;font-weight:600}
.optRow{display:flex;align-items:center;gap:9px;margin-bottom:8px}
.optRow input[type=radio]{width:20px;height:20px;flex:none;accent-color:var(--brand)}
.optRow .optIn{flex:1;padding:11px;border-radius:11px;border:1px solid var(--line);background:var(--bg);color:#fff;font-size:14px;font-family:inherit}
.optDel{flex:none;width:34px;height:34px;border-radius:9px;border:1px solid var(--line);background:var(--panel2);color:#fca5a5;cursor:pointer;font-size:13px}
.miniAdd{width:100%;padding:10px;border:1px dashed #a5acf4;background:transparent;color:var(--brand);border-radius:11px;font-weight:700;font-size:13px;cursor:pointer;font-family:inherit;margin:2px 0 14px}
.aiBtn{width:100%;display:flex;align-items:center;justify-content:center;gap:8px;padding:14px;border:none;border-radius:14px;background:linear-gradient(135deg,var(--navy),#1C8C7A);color:#fff;font-weight:800;font-size:14px;cursor:pointer;font-family:inherit;margin-bottom:10px}
.aiBtn .svi{width:18px;height:18px;color:var(--brand2,#f4c24a)}
.aiStatus{display:none;font-size:12.5px;margin:4px 2px;padding:10px 12px;border-radius:10px;line-height:1.6}
.aiStatus.on{display:block;color:var(--brand);background:rgba(14,77,67,0.12)}
.aiStatus.err{display:block;color:#fca5a5;background:rgba(224,85,106,.12)}
.toast{position:fixed;bottom:18px;left:50%;transform:translateX(-50%) translateY(40px);background:var(--navy);border:1px solid var(--brand);color:#fff;padding:11px 20px;border-radius:12px;font-weight:600;opacity:0;transition:.3s;z-index:60}
.toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
/* استوديو التصميم */
.dlabel{font-size:12.5px;color:var(--muted);margin:14px 2px 9px;font-weight:700}
.presets{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:6px}
.preset{position:relative;height:52px;border:1px solid var(--line);border-radius:12px;cursor:pointer;overflow:hidden;padding:0}
.preset span{position:absolute;left:0;right:0;bottom:0;font-size:9.5px;font-weight:700;color:#fff;background:rgba(0,0,0,.45);padding:2px;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dpv{border:1px solid var(--line);border-radius:18px;overflow:hidden;margin-bottom:8px;box-shadow:0 14px 34px -18px rgba(0,0,0,.7)}
.pvHead{padding:16px;display:flex;align-items:center;gap:11px}
.pvLogo{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;color:#122046;font-weight:800;font-size:18px;font-family:"Reem Kufi",sans-serif}
.pvName{font-family:"Reem Kufi",sans-serif;font-weight:800;font-size:19px;line-height:1}
.pvTag{color:#9fb0cf;font-size:11px;margin-top:3px}
.pvDot{width:10px;height:10px;border-radius:50%}
.pvBody{padding:16px;display:flex;align-items:center;gap:12px}
.pvTile{flex:1;border:1px solid;border-radius:14px;padding:12px;display:flex;flex-direction:column;gap:9px;align-items:flex-start;color:#eaf0ff;font-size:13px}
.pvTile b{font-family:"Reem Kufi",sans-serif;font-size:14px}
.pvIco{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;font-size:18px}
.pvCol{display:flex;flex-direction:column;align-items:center;gap:7px}
.pvBtn{border:none;border-radius:11px;padding:10px 20px;font-weight:800;color:#122046;font-family:inherit;cursor:default;font-size:13px}
.pvPrice{font-weight:800;font-size:13px}

/* ===== v3.2: قائمة جانبية بأقسام تنفتح (مثل أورنتس) + شريط تبويبات ===== */
.navHub{margin:2px 0}
.side .nav{color:var(--text)}.side .nav.on{color:#fff}.side .nav .em{opacity:1}
.side .nav em{font-style:normal;flex:1}
.side .nav .chev{font-style:normal;font-size:16px;opacity:.6;transition:transform .2s;transform:rotate(0deg)}
.navHub.open .nav .chev{transform:rotate(-90deg)}
.navSub{display:none;flex-direction:column;gap:2px;margin:4px 0 6px;padding-right:34px;position:relative}
.navSub:before{content:"";position:absolute;inset-block:4px;right:22px;width:2px;border-radius:2px;background:rgba(138,135,152,0.30)}
.navHub.open .navSub{display:flex}
.subBtn{display:block;width:100%;text-align:start;background:none;border:0;color:var(--muted);padding:9px 12px;border-radius:10px;font-family:inherit;font-weight:700;font-size:13.5px;cursor:pointer}
.subBtn:hover{color:var(--text);background:rgba(138,135,152,0.10)}
.subBtn.on{color:var(--brand);background:rgba(14,77,67,0.12)}
.navHub.open>.nav:not(.on){color:var(--text)}
.side .navOut{margin-top:auto;opacity:.85}
.hubBar{position:sticky;top:68px;z-index:9;padding:10px 16px 8px;background:rgba(250,250,253,0.90);}
.hubBar.hidden{display:none}
.hubIn{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;max-width:720px;margin:0 auto}
.hubIn::-webkit-scrollbar{display:none}
.hubTab{flex:none;white-space:nowrap;height:38px;padding:0 14px;border-radius:12px;border:0;background:var(--bg);box-shadow:var(--neo-sm,0 0 0 1px var(--line));color:var(--muted);font-family:inherit;font-weight:800;font-size:13.5px;cursor:pointer}
.hubTab.on{background:var(--text);color:var(--bg);box-shadow:0 6px 16px -10px rgba(0,0,0,.45)}
.stuFrame{width:100%;height:calc(100vh - 150px);min-height:520px;border:0;border-radius:18px;background:#f1f5f9;display:block}
@media(min-width:1000px){
 body{padding-right:272px}
 .side{transform:none!important;width:272px;box-shadow:none;border-left:1px solid rgba(138,135,152,0.18)}
 .sideScrim{display:none!important}.sideX,.menuTog{display:none!important}
 .wrap,.hubIn{max-width:900px}
}

.jwA .jwCard{background:var(--bg);border-radius:20px;box-shadow:var(--neo-out,0 0 0 1px var(--line));padding:16px;margin-bottom:12px}
.jwA input{color:var(--text)!important;font-weight:600}.jwA h3{margin:0 0 10px;font-size:16px}.jwA h3 small{color:var(--muted);font-weight:600}
.jwPrev{pointer-events:none;padding:6px 0}
.jwNote{color:var(--muted);font-size:12.5px;margin:6px 2px 10px;line-height:1.7}
.jwOpts{display:grid;grid-template-columns:1fr;gap:10px}
.jwOpt{text-align:start;border:2px solid transparent;border-radius:16px;padding:10px 12px;background:rgba(138,135,152,0.07);cursor:pointer;font-family:inherit;color:var(--text)}
.jwOpt.on{border-color:var(--brand);background:rgba(14,77,67,0.08)}
.jwOpt b{display:block;font-size:14.5px;margin-top:6px}.jwOpt small{color:var(--muted);font-size:12px}
.jwMini{pointer-events:none}
.jwCols{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.jwCol{border:2px solid transparent;border-radius:14px;padding:10px 6px;background:rgba(138,135,152,0.07);cursor:pointer;font-family:inherit;color:var(--text);text-align:center}
.jwCol.on{border-color:var(--brand)}
.jwCol i{display:block;width:30px;height:30px;border-radius:50%;margin:0 auto 6px}
.jwCol .cc-app{background:linear-gradient(135deg,#25d366 50%,#229ed9 50%)}.jwCol .cc-brand{background:var(--brand)}.jwCol .cc-mono{background:linear-gradient(135deg,#fff 50%,#1e293b 50%);box-shadow:inset 0 0 0 1px #cbd5e1}
.jwCol b{display:block;font-size:13px}.jwCol small{display:block;color:var(--muted);font-size:11px;line-height:1.4}
.jwIdeas{display:flex;flex-wrap:wrap;gap:6px;margin:-4px 0 10px}
.jwIdeas button{border:0;border-radius:99px;padding:6px 11px;font-family:inherit;font-size:12px;font-weight:700;cursor:pointer;background:rgba(14,77,67,0.10);color:var(--brand)}
@media(min-width:1000px){.jwOpts{grid-template-columns:1fr 1fr}}
</style></head><body>
<div class="hd"><button class="menuTog" id="menuTog" onclick="openSide()"></button><b>لوحة التحكم</b><span class="hdTitle" id="hdTitle"></span><a class="out" href="/admin/logout">خروج</a></div>
<div class="sideScrim" id="sideScrim" onclick="closeSide()"></div>
<aside class="side" id="side"></aside>
<nav class="hubBar hidden" id="hubBar"></nav>
<div class="wrap" id="content"></div>
<script src="/assets/brands.js"></script><script src="/assets/join_widget.js"></script>
<div class="ov" id="ov"><div class="form" id="form"></div></div>
<div class="ov" id="dialog"><div class="form" id="dialogCard" style="max-width:360px"></div></div>
<div class="toast" id="toast"></div>
<script>
const V="__VER__";let D={};
const $=s=>document.querySelector(s);
const esc=t=>(t==null?'':String(t)).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function toast(m){const t=$('#toast');t.textContent=m;t.classList.add('on');setTimeout(()=>t.classList.remove('on'),1800)}
const SIDE_GROUPS=[
 ['شكل المتجر',[['design','🎨','استوديو التصميم'],['settings','⚙️','الإعدادات والألوان'],['slides','🖼️','الهيدر المتحرك']]],
 ['المحتوى',[['categories','🗂️','الأقسام'],['groups','📚','المجموعات'],['products','📄','الملفات'],['exams','📝','الامتحانات'],['books','📘','كتب فطن']]],
 ['الطلاب',[['students','👥','طلابك والمشاركات']]],
 ['أخرى',[['supports','📞','التواصل'],['announcements','📢','الإعلانات']]],
];
const TAB_LABEL={};SIDE_GROUPS.forEach(g=>g[1].forEach(t=>TAB_LABEL[t[0]]=t[2]));
const TABS=SIDE_GROUPS.reduce((a,g)=>a.concat(g[1].map(t=>[t[0],t[2]])),[]);
const MENU_SVG='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
const WELCOME_DEFAULT='أهلاً فيك بمنصة توجيهي — كل المواد والملفات اللي بتحتاجها بمكان واحد، وحمّل اللي بدك إياه مباشرة.';
let cur='settings';
const HUBS=[
 ['المحتوى'],
 {id:'content',ic:'📚',label:'المواد والملفات',tabs:[['categories','الأقسام'],['groups','المجموعات'],['products','الملفات']]},
 {id:'exams',ic:'📝',label:'الامتحانات وفطن',tabs:[['exams','الامتحانات'],['books','كتب فطن']]},
 ['الطلاب'],
 {id:'students',ic:'👥',label:'طلابك والمشاركات',tabs:[['students','طلابك والمشاركات']]},
 ['شكل المنصة'],
 {id:'look',ic:'🎨',label:'شكل المنصة',tabs:[['design','استوديو التصميم'],['settings','الإعدادات والألوان'],['slides','الهيدر المتحرك'],['join','زر الانضمام']]},
 ['التواصل'],
 {id:'contact',ic:'📞',label:'التواصل والإعلانات',tabs:[['supports','التواصل'],['announcements','الإعلانات']]},
];
const HUB={},HUB_OF={},MOPEN={};
HUBS.forEach(x=>{if(x.id){HUB[x.id]=x;x.tabs.forEach(t=>HUB_OF[t[0]]=x);}});
function drawTabs(){
  const nm=(D.settings||{}).store_name||'Tawjihi';
  const ch=HUB_OF[cur];
  let h='<div class="sideHd"><div class="slg">'+esc(nm.trim().slice(0,1))+'</div><div><b>'+esc(nm)+'</b><small>لوحة التحكم</small></div><button class="sideX" onclick="closeSide()">✕</button></div>';
  h+=HUBS.map(x=>{
    if(Array.isArray(x))return '<div class="sideGrp">'+x[0]+'</div>';
    const multi=x.tabs.length>1,act=!!ch&&ch.id===x.id,open=multi&&(MOPEN[x.id]!==undefined?MOPEN[x.id]:act);
    return '<div class="navHub'+(open?' open':'')+'"><button class="nav'+(act?' on':'')+'" onclick="hubClick(\''+x.id+'\')"><span class="em">'+x.ic+'</span><em>'+x.label+'</em>'+(multi?'<i class="chev">‹</i>':'')+'</button>'+
      (multi?'<div class="navSub">'+x.tabs.map(t=>'<button class="subBtn'+(t[0]===cur?' on':'')+'" onclick="go(\''+t[0]+'\')">'+t[1]+'</button>').join('')+'</div>':'')+'</div>';
  }).join('');
  h+='<button class="nav navOut" onclick="location.href=\'/\'"><span class="em">↩</span><em>المنصة</em></button>';
  $('#side').innerHTML=h;
  const mt=$('#menuTog');if(mt&&!mt.innerHTML)mt.innerHTML=MENU_SVG;
  const ht=$('#hdTitle');if(ht)ht.textContent=TAB_LABEL[cur]||'';
  paintHubBar();
}
function hubClick(id){const x=HUB[id];if(x.tabs.length>1){const ch=HUB_OF[cur];const was=MOPEN[id]!==undefined?MOPEN[id]:(ch&&ch.id===id);MOPEN[id]=!was;drawTabs();return;}go(x.tabs[0][0]);}
function paintHubBar(){
  const bar=$('#hubBar');if(!bar)return;const x=HUB_OF[cur];
  if(!x||x.tabs.length<2){bar.classList.add('hidden');bar.innerHTML='';return;}
  bar.classList.remove('hidden');const hd=document.querySelector('.hd');bar.style.top=(hd?hd.offsetHeight:0)+'px';
  bar.innerHTML='<div class="hubIn">'+x.tabs.map(t=>'<button type="button" class="hubTab'+(t[0]===cur?' on':'')+'" onclick="go(\''+t[0]+'\')">'+t[1]+'</button>').join('')+'</div>';
  const on=bar.querySelector('.on');if(on&&on.scrollIntoView)try{on.scrollIntoView({block:'nearest',inline:'center'})}catch(e){}
}
function openSide(){$('#side').classList.add('on');$('#sideScrim').classList.add('on');}
function closeSide(){$('#side').classList.remove('on');$('#sideScrim').classList.remove('on');}
function applyAdminTheme(t){document.body.classList.toggle('lightAdmin',t==='light');}
async function load(){D=await(await fetch('/admin/api/all')).json();applyAdminTheme((D.settings||{}).admin_theme);const hk=(location.hash||'').slice(1);if(HUB_OF[hk])cur=hk;draw();}
function go(k){cur=k;closeSide();try{history.replaceState(null,'','#'+k)}catch(e){}draw();window.scrollTo(0,0);}
function draw(){drawTabs();if(cur==='students'){$('#content').innerHTML='<iframe class="stuFrame" src="/admin/students?embed=1"></iframe>';return;}if(cur==='settings')return drawSettings();if(cur==='join')return drawJoin();if(cur==='design'){VIEWS.design().catch(e=>toast(e.message));return;}
  const rows=D[cur]||[];
  $('#content').innerHTML='<button class="addBtn" onclick="edit(\''+cur+'\')">+ إضافة</button>'+
    (rows.map(r=>rowHTML(cur,r)).join('')||'<div style="color:var(--muted);text-align:center;padding:30px">لا يوجد — ابدأ بالإضافة.</div>');}
function rowHTML(t,r){
  let title='',sub='',tag='',img=r.image;
  if(t==='announcements'){title=r.title;sub=r.body;}
  else if(t==='slides'){title=r.title;sub=r.subtitle;}
  else if(t==='categories'){title=r.name;sub=(D.groups||[]).filter(g=>g.cat_id===r.id).length+' مجموعة · '+(D.products||[]).filter(p=>p.cat_id===r.id).length+' ملف';}
  else if(t==='groups'){const c=(D.categories||[]).find(x=>x.id===r.cat_id);title=r.name;sub=(c?c.name+' · ':'')+(D.products||[]).filter(p=>p.group_id===r.id).length+' ملف';}
  else if(t==='supports'){title=r.label;sub=r.value;}
  else if(t==='products'){const c=(D.categories||[]).find(x=>x.id===r.cat_id);const gp=(D.groups||[]).find(x=>x.id===r.group_id);title=r.name;sub=(c?c.name:'')+(gp?' / '+gp.name:'')+(r.price?' · '+r.price:'');if(r.file)tag='PDF مرفوع';}
  else if(t==='books'){title=r.subject;sub=r.title;if(!r.file)tag='ارفع ملف PDF';}
  else if(t==='exams'){const qc=(D.questions||[]).filter(q=>q.exam_id===r.id).length;title=r.name;sub=(r.subject?r.subject+' · ':'')+qc+' سؤال'+(+r.time_limit?' · '+r.time_limit+' دقيقة':'')+' · نجاح '+(r.pass_mark||50)+'%';if(!qc)tag='أضف أسئلة';}
  const icn=img?'<img src="'+esc(img)+'">':'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/></svg>';
  const extra=(t==='exams')?'<button class="mini qbtn" onclick="manageQs('+r.id+')">الأسئلة ('+((D.questions||[]).filter(q=>q.exam_id===r.id).length)+')</button>':'';
  return '<div class="row '+(+r.active?'':'off')+'"><div class="ic">'+icn+'</div><div class="bd"><b>'+esc(title||'(بدون عنوان)')+'</b>'+
    (sub?'<p>'+esc(sub)+'</p>':'')+(tag?'<span class="tag">'+tag+'</span>':'')+'</div>'+
    '<div class="act">'+extra+'<button class="mini" onclick=\'edit("'+t+'",'+JSON.stringify(r).replace(/'/g,"&#39;")+')\'>تعديل</button>'+
    '<button class="mini del" onclick="del(\''+t+'\','+r.id+')">حذف</button></div></div>';}

const FIELDS={
  announcements:[['title','العنوان','text'],['body','النص','area'],['active','ظاهر','bool'],['sort','الترتيب','num']],
  slides:[['title','العنوان','text'],['subtitle','الوصف','text'],['image','صورة (اختياري)','img'],['active','ظاهر','bool'],['sort','الترتيب','num']],
  categories:[['name','اسم المادة','text'],['image','صورة غلاف المادة (اختياري — بتظهر خلف الاسم)','img'],['active','ظاهر','bool'],['sort','الترتيب','num']],
  groups:[['cat_id','القسم','cat'],['name','اسم المجموعة','text'],['image','صورة (اختياري)','img'],['active','ظاهر','bool'],['sort','الترتيب','num']],
  supports:[['label','الاسم (مثل: دعم فني / واتساب)','text'],['value','الرقم الدولي أو اليوزر أو الرابط','text'],['active','ظاهر','bool'],['sort','الترتيب','num']],
  products:[['cat_id','القسم','cat'],['group_id','المجموعة (اختياري)','group'],['name','اسم الملف','text'],['descr','الوصف','area'],['price','السعر أو «مجاني»','text'],['file','ملف PDF','file'],['pages','','hidden'],['size','','hidden'],['image','صورة غلاف (اختياري — فاضي = أول صفحة تلقائياً)','img'],['wa','زر تواصل واتساب','bool'],['active','ظاهر','bool'],['sort','الترتيب','num']],
  exams:[['name','اسم الامتحان','text'],['subject','المادة (اختياري)','text'],['descr','وصف قصير (اختياري)','area'],['time_limit','مدة الامتحان بالدقائق (0 = بدون وقت)','num'],['pass_mark','علامة النجاح %','num'],['shuffle','ترتيب عشوائي للأسئلة والخيارات','bool'],['image','صورة (اختياري)','img'],['active','ظاهر','bool'],['sort','الترتيب','num']],
  books:[['subject','المادة (مثل: أحياء)','text'],['title','اسم الكتاب أو الصف (مثل: أحياء - الأول الثانوي)','text'],['file','ملف PDF للكتاب','file'],['active','ظاهر للطلاب','bool'],['sort','الترتيب','num']],
};
function fld(lbl,inner){return '<div class="fld">'+(lbl?'<label>'+lbl+'</label>':'')+inner+'</div>'}
function edit(t,r){
  r=r||{};
  const f=FIELDS[t].map(([k,lbl,ty])=>{
    const v=r[k]!=null?r[k]:(ty==='bool'?1:(ty==='num'?0:''));
    if(ty==='hidden')return '<input type="hidden" name="'+k+'" id="in_'+k+'" value="'+esc(v)+'">';
    if(ty==='area')return fld(lbl,'<textarea name="'+k+'">'+esc(v)+'</textarea>');
    if(ty==='bool')return fld('','<label class="sw"><input type="checkbox" name="'+k+'" '+(+v?'checked':'')+'> '+lbl+'</label>');
    if(ty==='num')return fld(lbl,'<input type="number" name="'+k+'" value="'+esc(v)+'">');
    if(ty==='cat'){const o=(D.categories||[]).map(c=>'<option value="'+c.id+'" '+(c.id==v?'selected':'')+'>'+esc(c.name)+'</option>').join('');return fld(lbl,'<select name="'+k+'">'+o+'</select>');}
    if(ty==='group'){const o='<option value="">— بدون مجموعة (ملف عام بالقسم) —</option>'+(D.groups||[]).map(gp=>{const c=(D.categories||[]).find(x=>x.id===gp.cat_id);return '<option value="'+gp.id+'" '+(gp.id==v?'selected':'')+'>'+esc((c?c.name+' / ':'')+gp.name)+'</option>';}).join('');return fld(lbl,'<select name="'+k+'">'+o+'</select>');}
    if(ty==='file'||ty==='img'){const acc=ty==='file'?'application/pdf':'image/*';
      return fld(lbl,'<div class="uprow"><input type="text" name="'+k+'" id="in_'+k+'" value="'+esc(v)+'" placeholder="رابط أو ارفع"><button type="button" class="upbtn" onclick="up(\''+k+'\',\''+acc+'\')">رفع</button></div><div class="fname" id="fn_'+k+'">'+(v?('الحالي: '+esc(v).split('/').pop()):'')+'</div>');}
    return fld(lbl,'<input type="text" name="'+k+'" value="'+esc(v)+'">');
  }).join('');
  $('#form').innerHTML='<h3>'+(r.id?'تعديل':'إضافة')+'</h3>'+f+
    '<div class="fbtns"><button class="save" onclick="save(\''+t+'\','+(r.id||'null')+')">حفظ</button><button class="cancel" onclick="closeOv()">إلغاء</button></div>';
  $('#ov').classList.add('on');
}
function closeOv(){$('#ov').classList.remove('on')}
function up(k,accept){
  const inp=document.createElement('input');inp.type='file';inp.accept=accept||'';inp.style.display='none';
  document.body.appendChild(inp);
  inp.onchange=()=>{const f=inp.files&&inp.files[0];inp.remove();if(f)upSend(k,f);};
  inp.click();
}
function upSend(k,f){
  const fn=document.getElementById('fn_'+k);
  const fd=new FormData();fd.append('file',f);
  const x=new XMLHttpRequest();x.open('POST','/admin/api/upload');x.timeout=0;
  x.upload.onprogress=e=>{if(e.lengthComputable){const pc=Math.round(e.loaded*100/e.total);toast('جارِ الرفع… '+pc+'%');if(fn)fn.textContent='جارِ الرفع… '+pc+'%';}};
  x.onload=()=>{
    let r={};try{r=JSON.parse(x.responseText)}catch(e){}
    if(x.status===200&&r.ok){
      const el=document.getElementById('in_'+k);if(el)el.value=r.url;
      if(fn)fn.textContent='تم رفع: '+r.name;
      if(k==='file'){const pp=document.getElementById('in_pages');if(pp&&r.pages!=null)pp.value=r.pages;const ss=document.getElementById('in_size');if(ss&&r.size!=null)ss.value=r.size;}
      toast('تم الرفع ✓');
    }else{
      const why=x.status===413?'الملف كبير جداً على Cloudflare (الحد 100 ميغا)':(x.status?('خطأ '+x.status):'تعذّر الاتصال');
      if(fn)fn.textContent='فشل الرفع';
      toast('فشل الرفع: '+why);
    }
  };
  x.onerror=()=>{if(fn)fn.textContent='فشل الرفع';toast('انقطع الاتصال أثناء الرفع، جرّب مرة ثانية');};
  x.ontimeout=()=>toast('انتهت مهلة الرفع');
  x.send(fd);
}
async function save(t,id){
  const data={};
  FIELDS[t].forEach(([k,,ty])=>{const el=$('#form [name="'+k+'"]');if(!el)return;data[k]=ty==='bool'?(el.checked?1:0):((ty==='num'||ty==='hidden')?(+el.value||0):el.value);});
  if(id)data.id=id;
  const res=await(await fetch('/admin/api/'+t+'/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})).json();
  if(res.ok){closeOv();toast('تم الحفظ ✓');await load();}
}
async function del(t,id){if(!confirm('متأكد من الحذف؟'))return;await fetch('/admin/api/'+t+'/del',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id})});toast('تم الحذف');await load();}

/* ===== محرّر أسئلة الامتحان ===== */
let _qExam=null,_qOpts=[],_qCorrect=0,_qEditId=null,_qEditSort=0;
async function reloadD(){D=await(await fetch('/admin/api/all')).json();}
function manageQs(eid){_qExam=eid;drawQs();}
function drawQs(){
  const e=(D.exams||[]).find(x=>x.id===_qExam)||{};
  const qs=(D.questions||[]).filter(q=>q.exam_id===_qExam).sort((a,b)=>(a.sort-b.sort)||(a.id-b.id));
  $('#content').innerHTML='<div class="qback" onclick="go(\'exams\')">‹ رجوع للامتحانات</div>'+
    '<div class="qHd"><b>أسئلة: '+esc(e.name||'')+'</b><span>'+qs.length+' سؤال</span></div>'+
    '<button class="aiBtn" onclick="aiModal()"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" style="width:18px;height:18px"><path d="M12 3l1.8 4.6L18.5 9l-4.7 1.4L12 15l-1.8-4.6L5.5 9l4.7-1.4z"/><path d="M19 15l.7 1.8L21.5 17.5l-1.8.7L19 20l-.7-1.8L16.5 17.5l1.8-.7z"/></svg>توليد أسئلة بالذكاء الاصطناعي من PDF</button>'+
    '<button class="addBtn" onclick="editQ()">+ إضافة سؤال يدوياً</button>'+
    (qs.map((q,i)=>qRow(q,i)).join('')||'<div style="color:var(--muted);text-align:center;padding:24px">ما في أسئلة بعد — ولّدها بالذكاء الاصطناعي أو أضفها يدوياً.</div>');
}
function qRow(q,i){
  let opts=[];try{opts=JSON.parse(q.opts||'[]');}catch(e){}
  const ct=opts[q.correct]!=null?opts[q.correct]:'—';
  return '<div class="row"><div class="ic qNo">'+(i+1)+'</div><div class="bd"><b>'+esc(q.text||'(بدون نص)')+'</b><p>✔ '+esc(ct)+' · '+opts.length+' خيار</p></div>'+
    '<div class="act"><button class="mini" onclick=\'editQ('+JSON.stringify(q).replace(/'/g,"&#39;")+')\'>تعديل</button>'+
    '<button class="mini del" onclick="delQ('+q.id+')">حذف</button></div></div>';
}
function editQ(q){
  q=q||{};
  try{_qOpts=q.opts?JSON.parse(q.opts):['',''];}catch(e){_qOpts=['',''];}
  if(!Array.isArray(_qOpts)||_qOpts.length<2)_qOpts=['',''];
  _qEditId=q.id||null;_qCorrect=(q.correct!=null?+q.correct:0);_qEditSort=(q.sort!=null?+q.sort:(D.questions||[]).filter(x=>x.exam_id===_qExam).length);
  $('#form').innerHTML='<h3>'+(q.id?'تعديل سؤال':'سؤال جديد')+'</h3>'+
    fld('نص السؤال','<textarea id="q_text" placeholder="اكتب السؤال هنا...">'+esc(q.text||'')+'</textarea>')+
    '<label class="qLbl">الخيارات — اختر دائرة الإجابة الصحيحة:</label><div id="q_opts"></div>'+
    '<button type="button" class="miniAdd" onclick="addOpt()">+ إضافة خيار</button>'+
    fld('توضيح الإجابة (اختياري — يظهر بالمراجعة)','<textarea id="q_explain" placeholder="ليش هاي الإجابة صحيحة...">'+esc(q.explain||'')+'</textarea>')+
    '<div class="fbtns"><button class="save" onclick="saveQ()">حفظ السؤال</button><button class="cancel" onclick="closeOv()">إلغاء</button></div>';
  drawOpts();$('#ov').classList.add('on');
}
function drawOpts(){
  $('#q_opts').innerHTML=_qOpts.map((o,i)=>'<div class="optRow"><input type="radio" name="qc" '+(i===_qCorrect?'checked':'')+' onclick="_qCorrect='+i+'" title="الإجابة الصحيحة"><input type="text" class="optIn" value="'+esc(o)+'" oninput="_qOpts['+i+']=this.value" placeholder="خيار '+(i+1)+'">'+(_qOpts.length>2?'<button type="button" class="optDel" onclick="delOpt('+i+')">✕</button>':'')+'</div>').join('');
}
function syncOpts(){document.querySelectorAll('#q_opts .optIn').forEach((el,i)=>{_qOpts[i]=el.value;});}
function addOpt(){syncOpts();_qOpts.push('');drawOpts();}
function delOpt(i){syncOpts();_qOpts.splice(i,1);if(_qCorrect>=_qOpts.length)_qCorrect=_qOpts.length-1;else if(_qCorrect>i)_qCorrect--;if(_qCorrect<0)_qCorrect=0;drawOpts();}
async function saveQ(){
  syncOpts();
  const text=($('#q_text').value||'').trim();
  const clean=[];let correct=-1;
  _qOpts.forEach((o,i)=>{o=(o||'').trim();if(o!==''){if(i===_qCorrect)correct=clean.length;clean.push(o);}});
  if(!text){toast('اكتب نص السؤال');return;}
  if(clean.length<2){toast('لازم خيارين على الأقل');return;}
  if(correct<0){toast('اختار الإجابة الصحيحة (لازم تكون خيار مكتوب)');return;}
  const data={exam_id:_qExam,text:text,opts:JSON.stringify(clean),correct:correct,explain:($('#q_explain').value||''),sort:_qEditSort};
  if(_qEditId)data.id=_qEditId;
  const res=await(await fetch('/admin/api/questions/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})).json();
  if(res.ok){closeOv();toast('تم حفظ السؤال ✓');await reloadD();drawQs();}
}
async function delQ(id){if(!confirm('حذف هذا السؤال؟'))return;await fetch('/admin/api/questions/del',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id})});toast('تم الحذف');await reloadD();drawQs();}

/* توليد الأسئلة بالذكاء الاصطناعي */
let _aiFile='';
function aiModal(){
  _aiFile='';
  $('#form').innerHTML='<h3>توليد أسئلة بالذكاء الاصطناعي</h3>'+
    '<div class="hint" style="margin-bottom:12px">ارفع ملف PDF وبيقرأه الذكاء الاصطناعي ويطلّع أسئلة اختيار من متعدد تلقائياً مع الإجابات والتوضيح. (يحتاج مفتاح Gemini من الإعدادات)</div>'+
    fld('ملف PDF','<div class="uprow"><input type="text" id="ai_file" placeholder="لم يُرفع ملف بعد" readonly><button type="button" class="upbtn" onclick="aiUp()">رفع PDF</button></div><div class="fname" id="ai_fn"></div>')+
    fld('عدد الأسئلة المطلوب (1 - 60)','<input type="number" id="ai_count" value="20" min="1" max="60">')+
    '<div id="ai_status" class="aiStatus"></div>'+
    '<div class="fbtns"><button class="save" id="ai_go" onclick="aiGo()">توليد الأسئلة</button><button class="cancel" onclick="closeOv()">إلغاء</button></div>';
  $('#ov').classList.add('on');
}
function aiUp(){
  const inp=document.createElement('input');inp.type='file';inp.accept='application/pdf';
  inp.onchange=async()=>{if(!inp.files[0])return;const fd=new FormData();fd.append('file',inp.files[0]);const fn=$('#ai_fn');fn.textContent='جارِ الرفع...';
    const r=await(await fetch('/admin/api/upload',{method:'POST',body:fd})).json();
    if(r.ok){_aiFile=r.url;$('#ai_file').value=r.name;fn.textContent='تم رفع: '+r.name+(r.pages?(' ('+r.pages+' صفحة)'):'');}else fn.textContent='فشل الرفع';};
  inp.click();
}
async function aiGo(){
  if(!_aiFile){toast('ارفع ملف PDF أولاً');return;}
  let count=+($('#ai_count').value||20);if(count<1)count=1;if(count>60)count=60;
  const btn=$('#ai_go'),st=$('#ai_status');btn.disabled=true;btn.textContent='جاري التوليد...';
  st.className='aiStatus on';st.textContent='الذكاء الاصطناعي يقرأ الملف ويكتب '+count+' سؤال... (ممكن ياخد نص دقيقة لدقيقة)';
  try{
    const r=await(await fetch('/admin/api/ai-generate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({exam_id:_qExam,file:_aiFile,count:count})})).json();
    if(r.ok){closeOv();toast('تم توليد '+r.added+' سؤال ✓');await reloadD();drawQs();}
    else{st.className='aiStatus err';st.textContent=r.msg||'تعذّر التوليد';btn.disabled=false;btn.textContent='توليد الأسئلة';}
  }catch(e){st.className='aiStatus err';st.textContent='خطأ بالاتصال، جرّب مرة ثانية';btn.disabled=false;btn.textContent='توليد الأسئلة';}
}


/* ===== زر الانضمام (مثل أورنتس) ===== */
const JNAMES={ticket:['تذكرة','كعب ملوّن وخط مخرّم. أنيق وما بياخد محل.'],card:['بطاقة','أيقونة ناعمة وزر «انضم» صغير.'],pill:['سطر صغير','كبسولة رفيعة بسطر واحد. الأصغر.'],icons:['أيقونات','جملة وجنبها أزرار دائرية. حلوة إذا عندك واتساب وتيليجرام.'],classic:['العريض','الزر الملوّن الكبير.']};
const JCOLS=[['app','ألوان التطبيق','أخضر واتساب، أزرق تيليجرام'],['brand','لون منصتك','نفس لون الأزرار'],['mono','هادئ','أبيض أو غامق، والأيقونة بلونها']];
const JIDEAS={title:['انضم لمجتمعنا على واتساب','خلّيك معنا على واتساب','جروب الطلاب على واتساب'],sub:['آخر الأخبار والملفات أول بأول','الملفات الجديدة والمواعيد أول بأول','أسئلة وأجوبة مع زملائك','']};
let JF=null;
function jLink(v,k){v=String(v||'').trim();if(k==='tg'&&/^@?[A-Za-z0-9_]{4,}$/.test(v))return 'https://t.me/'+v.replace(/^@/,'');if(k==='wa'&&/^\+?\d{8,15}$/.test(v.replace(/ /g,'')))return 'https://wa.me/'+v.replace(/\D/g,'');return v;}
function jCfg(){return {join_style:JF.style,join_color:JF.color,join_wa:jLink(JF.wa,'wa'),join_wa_text:JF.wa_text,join_wa_sub:JF.wa_sub,join_tg:jLink(JF.tg,'tg'),join_tg_text:JF.tg_text,join_tg_sub:JF.tg_sub};}
function jItems(){const c=jCfg(),l=[];if(/^https?:\/\//.test(c.join_wa))l.push({k:'wa',url:'#',title:c.join_wa_text||JW.DEF.wa.title,sub:c.join_wa_sub});
  if(/^https?:\/\//.test(c.join_tg))l.push({k:'tg',url:'#',title:c.join_tg_text||JW.DEF.tg.title,sub:c.join_tg_sub});
  return l.length?l:[{k:'wa',url:'#',title:c.join_wa_text||JW.DEF.wa.title,sub:c.join_wa_sub}];}
function drawJoin(){
  if(!window.JW){$('#content').innerHTML='<div class="row"><div class="bd">ما قدرت أحمّل زر الانضمام. حدّث الصفحة.</div></div>';return;}
  const s=D.settings||{};
  if(!JF)JF={style:JW.STYLES.includes(s.join_style)?s.join_style:'ticket',color:JW.COLORS.includes(s.join_color)?s.join_color:'app',
    wa:s.join_wa||'',wa_text:s.join_wa_text||'',wa_sub:s.join_wa_sub==null?'آخر الأخبار والملفات أول بأول':s.join_wa_sub,
    tg:s.join_tg||'',tg_text:s.join_tg_text||'',tg_sub:s.join_tg_sub==null?JW.DEF.tg.sub:s.join_tg_sub};
  const inp=(k,lbl,ph,extra)=>fld(lbl,'<input id="jw_'+k+'" '+(extra||'')+' placeholder="'+esc(ph)+'" value="'+esc(JF[k])+'">');
  const ideas=(k,l)=>'<div class="jwIdeas">'+l.map(t=>'<button type="button" onclick="jIdea(\''+k+'\',this)" data-v="'+esc(t)+'">'+(t?esc(t):'بلا سطر')+'</button>').join('')+'</div>';
  $('#content').innerHTML='<div class="jwA">'+
   '<div class="jwCard"><h3>كيف بيبيّن عند الطالب</h3><div class="jwPrev" id="jwPrev"></div><p class="jwNote">هيك بيطلع بالرئيسية تحت الهيدر المتحرك.</p></div>'+
   '<div class="jwCard"><h3>الشكل</h3><div class="jwOpts" id="jwOpts"></div></div>'+
   '<div class="jwCard"><h3>اللون</h3><div class="jwCols">'+JCOLS.map(c=>'<button type="button" class="jwCol" data-col="'+c[0]+'" onclick="jSet(\'color\',\''+c[0]+'\')"><i class="cc-'+c[0]+'"></i><b>'+c[1]+'</b><small>'+c[2]+'</small></button>').join('')+'</div></div>'+
   '<div class="jwCard"><h3>واتساب</h3>'+inp('wa','الرابط (جروب، مجتمع، قناة، أو رقم)','https://chat.whatsapp.com/...','dir="ltr" inputmode="url"')+
     inp('wa_text','العنوان',JW.DEF.wa.title,'maxlength="60"')+ideas('wa_text',JIDEAS.title)+
     inp('wa_sub','السطر الصغير تحته','فاضي = بلا سطر','maxlength="70"')+ideas('wa_sub',JIDEAS.sub)+'</div>'+
   '<div class="jwCard"><h3>تيليجرام <small>(اختياري)</small></h3>'+inp('tg','الرابط (قناة أو يوزر)','https://t.me/...','dir="ltr" inputmode="url"')+
     inp('tg_text','العنوان',JW.DEF.tg.title,'maxlength="60"')+inp('tg_sub','السطر الصغير تحته','فاضي = بلا سطر','maxlength="70"')+'</div>'+
   '<p class="jwNote">الرابط الفاضي ما بيبيّن زرّه. إذا ما حطيت رابط واتساب، الزر بيفتح محادثة على رقم الواتساب الرئيسي.</p>'+
   '<button class="addBtn" onclick="saveJoin()">حفظ زر الانضمام</button></div>';
  document.querySelectorAll('#content [id^="jw_"]').forEach(i=>i.oninput=()=>{JF[i.id.slice(3)]=i.value;jPaint();});
  jPaint();}
function jIdea(k,b){JF[k]=b.getAttribute('data-v');const i=$('#jw_'+k);if(i)i.value=JF[k];jPaint();}
function jSet(k,v){JF[k]=v;jPaint();}
function jPaint(){const c=jCfg(),it=jItems();
  $('#jwPrev').innerHTML=JW.render(c,{items:it})||'';
  $('#jwOpts').innerHTML=JW.STYLES.map(st=>{const n=JNAMES[st]||[st,''];return '<div role="button" tabindex="0" class="jwOpt'+(JF.style===st?' on':'')+'" onclick="jSet(\'style\',\''+st+'\')"><div class="jwMini">'+JW.render(Object.assign({},c,{join_style:st}),{items:it})+'</div><b>'+n[0]+'</b><small>'+n[1]+'</small></div>';}).join('');
  document.querySelectorAll('#content .jwCol').forEach(b=>b.classList.toggle('on',b.getAttribute('data-col')===JF.color));}
async function saveJoin(){const c=jCfg();
  if(c.join_wa&&!/^https?:\/\//.test(c.join_wa)){toast('رابط الواتساب لازم يبلش بـ https://');return;}
  if(c.join_tg&&!/^https?:\/\//.test(c.join_tg)){toast('رابط التيليجرام لازم يبلش بـ https://');return;}
  const r=await(await fetch('/admin/api/settings/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(c)})).json();
  if(r.ok){toast('تم حفظ زر الانضمام ✓');JF=null;await load();}else toast('ما انحفظ، جرّب مرة ثانية');}
function drawSettings(){
  const s=D.settings||{};
  const F=[['store_name','اسم الموقع','text'],['tagline','الوصف تحت الاسم','text'],
    ['logo_url','اللوجو','img'],
    ['nebras_img','صورة فطن (واجهة المساعد)','img'],
    ['whatsapp','رقم واتساب رئيسي (دولي بدون +) — للتواصل والدعم','text'],
    ['ticker_text','نص الشريط المتحرك','area'],
    ['welcome_msg','الرسالة الترحيبية (تظهر بأعلى الرئيسية)','welcome'],
    ['exam_date','تاريخ الامتحان (للعدّاد التنازلي — اتركه فاضي لإخفائه)','date'],
    ['exam_label','اسم الامتحان','text'],
    ['sound_mode','صوت السماعة اللي جنب الشريط المتحرك','smode'],
    ['sound_url','ملف الصوت (MP3) — بيشتغل لما الطالب يضغط السماعة','audio'],
    ['admin_theme','شكل لوحة الإدارة','atheme'],
    ['ai_keys','مفاتيح Gemini API (لتوليد الأسئلة بالذكاء الاصطناعي)','aikeys'],
    ['ai_model','موديل الذكاء الاصطناعي','text'],
    ['google_client_id','Google Client ID (دخول الطلاب بجوجل)','text'],
    ['google_client_secret','Google Client Secret','text'],
    ['site_url','رابط الموقع الكامل (مثلاً https://tawjihi.lol) — فاضي = تلقائي','text'],
    ['google_verify','كود التحقق من Google Search Console (اختياري — الكود بس، بدون باقي الوسم)','text'],
    ['intro_enabled','إظهار الإعلانات عند الدخول','bool'],['admin_pass','كلمة سر اللوحة','text']];
  const h=F.map(([k,lbl,ty])=>{
    const v=s[k]!=null?s[k]:'';
    if(ty==='date')return fld(lbl,'<input type="date" id="st_'+k+'" value="'+esc(v)+'">');
    if(ty==='welcome')return fld(lbl,'<textarea id="st_welcome_msg">'+esc(v)+'</textarea><button type="button" class="upbtn" style="margin-top:7px" onclick="document.getElementById(\'st_welcome_msg\').value=WELCOME_DEFAULT">رجّع الافتراضية</button>');
    if(ty==='jstyle'){const o=[['ticket','تذكرة'],['card','بطاقة'],['pill','سطر صغير'],['icons','أيقونات'],['classic','عريض']].map(x=>'<option value="'+x[0]+'" '+((v||'ticket')===x[0]?'selected':'')+'>'+x[1]+'</option>').join('');return fld(lbl,'<select id="st_join_style">'+o+'</select>');}
    if(ty==='jcolor'){const o=[['app','ألوان واتساب وتيليجرام'],['brand','لون متجرك'],['mono','هادئ']].map(x=>'<option value="'+x[0]+'" '+((v||'app')===x[0]?'selected':'')+'>'+x[1]+'</option>').join('');return fld(lbl,'<select id="st_join_color">'+o+'</select>');}
    if(ty==='atheme'){const o=[['dark','داكن (كحلي/ذهبي)'],['light','فاتح']].map(x=>'<option value="'+x[0]+'" '+((v||'dark')===x[0]?'selected':'')+'>'+x[1]+'</option>').join('');return fld(lbl,'<select id="st_admin_theme" onchange="applyAdminTheme(this.value)">'+o+'</select>');}
    if(ty==='smode'){const o=[['off','بدون صوت'],['music','ملف صوت أرفعه أنا'],['speech','قراءة نص الشريط بصوت']].map(x=>'<option value="'+x[0]+'" '+((v||'off')===x[0]?'selected':'')+'>'+x[1]+'</option>').join('');return fld(lbl,'<select id="st_sound_mode" onchange="toggleSndRow(this.value)">'+o+'</select><div class="hint">موسيقى خلفية: ارفع ملف صوتي ويطلع زر صوت بالموقع. قراءة صوتية: زر الصوت بيقرأ كتابة الهيدر بصوت عربي تلقائي.</div>');}
    if(ty==='aikeys'){const pre=v||(s.ai_key||'');return fld(lbl,'<textarea id="st_ai_keys" rows="4" placeholder="AIza... (مفتاح أول)&#10;AIza... (مفتاح ثاني)&#10;AIza... (مفتاح ثالث)" autocomplete="off" style="direction:ltr;text-align:left">'+esc(pre)+'</textarea><div class="hint">حط كل مفتاح بسطر لحاله. بيتناوبوا تلقائياً، وإذا واحد تعب أو تجاوز الحد اليومي بينتقل للي بعده فوراً — خدمة أسرع وأثبت للطلاب. احصل على مفاتيح مجانية من Google AI Studio (aistudio.google.com) ← Get API key. تبقى محفوظة بالسيرفر فقط.</div>');}
    if(ty==='audio')return '<div class="fld" id="row_sound_url" style="'+((s.sound_mode||'off')==='music'?'':'display:none')+'"><label>'+lbl+'</label><div class="uprow"><input type="text" id="st_sound_url" value="'+esc(v)+'" placeholder="رابط أو ارفع ملف صوتي"><button type="button" class="upbtn" onclick="upSet(\'sound_url\',\'audio/*\')">رفع</button></div><div class="fname">'+(v?('الحالي: '+esc(v).split('/').pop()):'')+'</div></div>';
    if(ty==='area')return fld(lbl,'<textarea id="st_'+k+'">'+esc(v)+'</textarea>');
    if(ty==='bool')return fld('','<label class="sw"><input type="checkbox" id="st_'+k+'" '+(v==='1'||v===1?'checked':'')+'> '+lbl+'</label>');
    if(ty==='color')return fld(lbl,'<div class="uprow"><input type="color" id="st_'+k+'" value="'+esc(v||'#E9A827')+'" oninput="document.getElementById(\'sx_'+k+'\').value=this.value"><input type="text" id="sx_'+k+'" value="'+esc(v)+'" placeholder="#RRGGBB" oninput="document.getElementById(\'st_'+k+'\').value=this.value"></div>');
    if(ty==='img')return fld(lbl,'<div class="uprow"><input type="text" id="st_'+k+'" value="'+esc(v)+'" placeholder="رابط أو ارفع"><button type="button" class="upbtn" onclick="upSet(\''+k+'\')">رفع</button></div><div class="fname">'+(v?('الحالي: '+esc(v).split('/').pop()):'')+'</div>');
    return fld(lbl,'<input type="text" id="st_'+k+'" value="'+esc(v)+'">');
  }).join('');
  $('#content').innerHTML='<div class="secT">إعدادات الموقع</div>'+h+
    '<button class="addBtn" style="border-style:solid;background:linear-gradient(145deg,var(--brand),var(--brand2));color:var(--onBrand)" onclick="saveSettings()">حفظ الإعدادات</button>'+
    '<div class="hint">بعد تغيير الألوان أو الاسم أو اللوجو، حدّث صفحة الموقع لتشوف التغيير.</div>';
}
async function upSet(k,accept){const inp=document.createElement('input');inp.type='file';inp.accept=accept||'image/*';
  inp.onchange=async()=>{if(!inp.files[0])return;const fd=new FormData();fd.append('file',inp.files[0]);toast('جارِ الرفع...');
    const r=await(await fetch('/admin/api/upload',{method:'POST',body:fd})).json();
    if(r.ok){document.getElementById('st_'+k).value=r.url;const fn=document.querySelector('#row_'+k+' .fname');if(fn)fn.textContent='الحالي: '+r.name;toast('تم الرفع ✓');}else toast('فشل الرفع');};inp.click();}
function toggleSndRow(v){const r=document.getElementById('row_sound_url');if(r)r.style.display=(v==='music')?'':'none';}
async function saveSettings(){
  const data={};
  ['store_name','tagline','logo_url','nebras_img','join_wa','join_wa_text','join_tg','join_tg_text','join_style','join_color','whatsapp','ticker_text','welcome_msg','exam_date','exam_label','sound_mode','sound_url','admin_theme','ai_keys','ai_model','google_client_id','google_client_secret','site_url','google_verify','admin_pass'].forEach(k=>{const e=$('#st_'+k);if(e)data[k]=e.value;});
  const ie=$('#st_intro_enabled');if(ie)data.intro_enabled=ie.checked?'1':'0';
  const res=await(await fetch('/admin/api/settings/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})).json();
  if(res.ok){toast('تم حفظ الإعدادات ✓');await load();}
}

/* ===== استوديو التصميم ===== */
function openOverlay(s){const e=document.querySelector(s);if(e)e.classList.add('on')}
function closeOverlay(s){const e=document.querySelector(s);if(e)e.classList.remove('on')}
function fmtDate(t){try{const n=+t;return new Date(n&&n<1e12?n*1000:n).toLocaleDateString('ar-SY',{day:'numeric',month:'short',year:'numeric'})}catch(e){return ''}}
function ask({ title, text = '', icon = '✓', fields = [], confirmText = 'تأكيد', danger = false }) {
  return new Promise(resolve => {
    const body = fields.map(f => {
      const nm = `name="${f.name}"`, req = f.required ? 'required' : '', ph = `placeholder="${esc(f.placeholder || '')}"`, val = esc(f.value ?? '');
      let ctl;
      if (f.type === 'textarea') ctl = `<textarea ${nm} ${req} ${ph} rows="${f.rows || 3}">${val}</textarea>`;
      else if (f.type === 'select') ctl = `<select ${nm}>${f.options.map(o => `<option value="${esc(o[0])}" ${String(o[0]) === String(f.value) ? 'selected' : ''}>${esc(o[1])}</option>`).join('')}</select>`;
      else ctl = `<input ${nm} type="${f.type || 'text'}" ${req} ${ph} value="${val}">`;
      return `<label class="f"><span>${esc(f.label)}</span>${ctl}</label>`;
    }).join('');
    $('#dialogCard').innerHTML = `<form id="dlgForm"><div style="font-size:34px;text-align:center">${danger ? '⚠️' : icon}</div><h3 style="text-align:center">${esc(title)}</h3>${text ? `<p class="muted" style="margin:0 0 14px;text-align:center">${esc(text)}</p>` : ''}${body}<div style="display:flex;gap:10px;margin-top:14px"><button type="button" class="btn" id="dlgCancel" style="flex:1">إلغاء</button><button class="btn ${danger ? 'danger' : 'primary'}" type="submit" style="flex:1">${esc(confirmText)}</button></div></form>`;
    openOverlay('#dialog');
    const form = $('#dlgForm'); const first = form.querySelector('input,textarea,select'); if (first) setTimeout(() => first.focus(), 60);
    const done = v => { closeOverlay('#dialog'); resolve(v); };
    $('#dlgCancel').onclick = () => done(null);
    form.onsubmit = e => { e.preventDefault(); done(Object.fromEntries(new FormData(form))); };
  });
}
const confirmBox = (title, text, confirmText = 'تأكيد', danger = true) => ask({ title, text, confirmText, danger }).then(v => v !== null);
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const VIEWS={};
async function api(url,opt={}){opt.headers=typeof opt.body==='string'?{'Content-Type':'application/json',...(opt.headers||{})}:{...(opt.headers||{})};const r=await fetch(url,opt);const j=await r.json().catch(()=>({}));if(!r.ok)throw new Error(j.error||('خطأ '+r.status));return j;}
const post=(url,body)=>api(url,{method:'POST',body:JSON.stringify(body||{})});
load();
</script><script src="/assets/design.js"></script><script src="/assets/design_studio.js"></script></body></html>"""
