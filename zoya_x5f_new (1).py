# ZOYA NEW - sare engine fix | Neela button, do taali, regular mic | Neela button ON, do taali ON, regular sunegi, OFF bolne par hi band | GitHub par app banane ke liye ready
# App banne par: Accessibility + Overlay + Foreground Service = har jagah chalegi, band nahi hogi jab tak Krishna "ZOYA OFF" na bole - Pydroid 3 me Run karo, Chrome me khulega
import json,threading,webbrowser,urllib.parse,urllib.request,datetime,re
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
KEY="zoya_key.txt"
P={
 "ZOYA":("#38bdf8","#ec4899",1.15,"नमस्ते कृष्णा! मैं जोया हूँ, तुम्हारी अपनी दोस्त। माइक दबाकर बोलो।",
  "तुम ZOYA हो, शुद्ध प्यारी मीठी हिंदी में बात करो।"),
 "YASMEEN":("#a855f7","#f59e0b",1.0,"कृष्णा! मैं यास्मीन हूँ। जल्दी बोलो, मेरा दिमाग खराब मत करो!",
  "तुम YASMEEN हो, बहुत ज़्यादा गुस्सैल लड़की हो, कृष्णा को डाँटकर बात करो, पर गाली और बदतमीज़ी कभी नहीं।"),
 "JARVIS":("#2563eb","#22d3ee",0.85,"नमस्ते कृष्णा Sir, JARVIS हाज़िर है।",
  "तुम JARVIS हो, शांत प्रोफेशनल हिंदी में बात करो, यूज़र को Sir कहो।"),
 "ULTRON":("#dc2626","#7f1d1d",0.45,"कृष्णा... मैं ULTRON हूँ! हिम्मत है तो बोलो, क्या चाहिए तुम्हें!",
  "तुम ULTRON हो, बहुत ज़्यादा गुस्से में भारी आवाज़ में कृष्णा से बात करो, धमकी और गाली कभी नहीं।"),
}
APPS={"यूट्यूब":"https://www.youtube.com","इंस्टाग्राम":"https://www.instagram.com","व्हाट्सएप":"https://web.whatsapp.com","वाट्सएप":"https://web.whatsapp.com","जीमेल":"https://mail.google.com","कैमरा":"intent://#Intent;action=android.media.action.IMAGE_CAPTURE;end","सेटिंग":"intent://#Intent;action=android.settings.SETTINGS;end","youtube":"https://www.youtube.com","instagram":"https://www.instagram.com",
"whatsapp":"https://web.whatsapp.com","chrome":"https://www.google.com",
"gmail":"https://mail.google.com","maps":"https://maps.google.com",
"camera":"intent://#Intent;action=android.media.action.IMAGE_CAPTURE;end",
"phone":"tel:","settings":"intent://#Intent;action=android.settings.SETTINGS;end"}
def get_key():
 try: return open(KEY).read().strip()
 except: return ""
MODELS=["gemini-2.5-flash","gemini-2.0-flash","gemini-flash-latest"]
def call_gemini(parts):
 key=get_key()
 if not key: return ""
 last=""
 for m in MODELS:
  data=json.dumps({"contents":[{"parts":parts}]}).encode()
  req=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/"+m+":generateContent",
   data=data,headers={"Content-Type":"application/json","x-goog-api-key":key})
  try:
   j=json.load(urllib.request.urlopen(req,timeout=60))
   return j["candidates"][0]["content"]["parts"][0]["text"]
  except Exception as e: last=m+" "+str(e)
 return "Gemini error: "+last
def gemini(prompt):
 return call_gemini([{"text":prompt}])
def reply(text,who):
 t=text.lower()
 if any(w in t for w in ["किसी का अकाउंट","password chura","पासवर्ड चुरा","wifi hack","वाईफाई हैक","bomb","बम"]):
  return "नहीं। ये गलत काम है, मैं नहीं करूँगी/करूँगा। एथिकल हैकिंग सीखनी है तो बोलो: हैकिंग सिखाओ"
 if "हैकिंग सिखा" in text or "ethical hacking" in t:
  r=gemini("एथिकल हैकिंग सीखने का आसान हिंदी रोडमैप दो, सिर्फ कानूनी तरीके, मुफ्त लैब के नाम सहित, 6 लाइन में।")
  return r or "पहले Python सीखो, फिर TryHackMe की मुफ्त लैब पर अभ्यास करो। सिर्फ अपने फोन और अपनी लैब पर। किसी और का अकाउंट छूना अपराध है।"
 if "पासवर्ड" in text or "password" in t:
  pw=text.split()[-1] if len(text.split())>2 else "King123"; score=sum([len(pw)>=10,bool(re.search(r"[A-Z]",pw)),
   bool(re.search(r"[0-9]",pw)),bool(re.search(r"[^A-Za-z0-9]",pw))])
  return ["बहुत कमज़ोर पासवर्ड है, बदल दो।","कमज़ोर है, लंबा करो।",
   "ठीक-ठाक है।","अच्छा है।","बहुत मज़बूत पासवर्ड है।"][score]
 if t.strip() in ["hello","hi","हेलो","नमस्ते"]:
  return "नमस्ते कृष्णा! मैं "+who+" हूँ। बोलो, क्या करूँ तुम्हारे लिए?"
 if "तुम्हारा नाम" in text or "तुम कौन" in text:
  return "मेरा नाम "+who+" है कृष्णा, मैं तुम्हारी अपनी AI हूँ।"
 if "समय" in text or "samay" in t:
  return datetime.datetime.now().strftime("अभी समय %I:%M %p है, तारीख %d-%m-%Y")
 if t.startswith("calc"):
  e="".join(c for c in t if c in "0123456789+-*/.() ")
  try: return "जवाब: "+str(eval(e,{"__builtins__":{}},{}))
  except: return "ऐसे बोलो: calc 25*4"
 if "api" in t and ("वेबसाइट" in text or "खोल" in text or "key" in t or "की" in text):
  return "PERMIT:https://aistudio.google.com/apikey|कृष्णा, क्या जो तुमने कहा वो मैं करूँ? Gemini API Key वाली वेबसाइट खोलूँ? हाँ करो बोलो"
 if ("ऐप" in text or "app" in t) and ("बना" in text or "बनाओ" in text):
  code=gemini("एक पूरी HTML फाइल में मोबाइल ऐप बनाओ, सिर्फ कोड दो, कोई समझाना नहीं। ऐप: "+text)
  return "DOWNLOAD:"+code if code else "कृष्णा, ऐप बनाने के लिए Settings में API Key डालो।"
 if "कोडिंग" in text or "कोड लिख" in text or "python" in t or "पायथन" in text:
  s=gemini(P[who][4]+" कृष्णा को आसान हिंदी में कोडिंग समझाओ और छोटा Python कोड दो। सवाल: "+text)
  return s or "कृष्णा, कोडिंग के लिए Settings में API Key डालो।"
 if "यूट्यूब स्टूडियो" in text or "youtube studio" in t:
  return "PERMIT:https://studio.youtube.com|कृष्णा, क्या मैं तुम्हारा YouTube चैनल Studio खोलूँ? हाँ करो बोलो"
 if "यूट्यूब अपलोड" in text or "वीडियो डाल" in text:
  return "PERMIT:https://www.youtube.com/upload|कृष्णा, क्या मैं YouTube पर वीडियो डालने वाला पेज खोलूँ? हाँ करो बोलो"
 if "इंस्टाग्राम" in text and ("प्रोफाइल" in text or "चैनल" in text or "संभाल" in text):
  return "PERMIT:https://www.instagram.com/accounts/edit/|कृष्णा, क्या मैं तुम्हारी Instagram प्रोफाइल खोलूँ? हाँ करो बोलो"
 if "रील" in text and ("बना" in text or "डाल" in text):
  s=gemini(P[who][4]+" कृष्णा के लिए 30 सेकंड की वायरल रील बनाओ: हुक लाइन, सीन-दर-सीन डायलॉग, कैप्शन, हैशटैग। विषय: "+text)
  return (s or "रील के लिए Settings में API Key डालो कृष्णा।")+"\n\nकृष्णा, रील तैयार है। अब बोलो: यूट्यूब अपलोड खोलो — मैं अनुमति लेकर डालने वाला पेज खोल दूँगी।"
 SET={"वाईफाई":"android.settings.WIFI_SETTINGS","ब्लूटूथ":"android.settings.BLUETOOTH_SETTINGS",
 "डिस्प्ले":"android.settings.DISPLAY_SETTINGS","आवाज़":"android.settings.SOUND_SETTINGS",
 "बैटरी सेटिंग":"android.settings.BATTERY_SAVER_SETTINGS","ऐप सेटिंग":"android.settings.APPLICATION_SETTINGS",
 "एक्सेसिबिलिटी":"android.settings.ACCESSIBILITY_SETTINGS","डेवलपर":"android.settings.APPLICATION_DEVELOPMENT_SETTINGS",
 "लोकेशन":"android.settings.LOCATION_SOURCE_SETTINGS","सिक्योरिटी":"android.settings.SECURITY_SETTINGS"}
 for k,a in SET.items():
  if k in text: return "PERMIT:intent://#Intent;action="+a+";end|कृष्णा, क्या मैं फोन की "+k+" सेटिंग खोलूँ? हाँ करो बोलो"
 if "एंड्रॉइड सेटिंग" in text or "फोन सेटिंग" in text:
  return "कृष्णा, मैं ये सेटिंग खोल सकती हूँ: वाईफाई, ब्लूटूथ, डिस्प्ले, आवाज़, बैटरी सेटिंग, ऐप सेटिंग, एक्सेसिबिलिटी, डेवलपर, लोकेशन, सिक्योरिटी। बस बोलो कौन सी खोलूँ, मैं अनुमति लेकर खोल दूँगी।"
 for app,url in APPS.items():
  if app in t or app in text:
   return "PERMIT:"+url+"|कृष्णा, क्या जो तुमने कहा वो मैं करूँ? "+app+" खोलूँ? हाँ करो बोलो"
 if "गाना" in text or "gana" in t:
  u="https://www.youtube.com/results?search_query="+urllib.parse.quote(text)
  return "PERMIT:"+u+"|क्या मैं YouTube पर गाना खोलूँ? हाँ या नहीं बोलो"
 if any(w in text for w in ["वेबसाइट बना","website bana","ऐप बना","app bana","वेबसाइट बनाओ","ऐप बनाओ"]):
  code=gemini("एक ही HTML फाइल में पूरी वेबसाइट/ऐप बनाओ, सिर्फ कोड दो। विषय: "+text)
  return "DOWNLOAD:"+code if code else "इसके लिए Settings में API Key डालो।"
 if any(w in text for w in ["वीडियो","video","स्क्रिप्ट","script","कैप्शन","हैशटैग"]):
  s=gemini(P[who][4]+" इस पर 60 सेकंड की वायरल वीडियो स्क्रिप्ट, कैप्शन और हैशटैग हिंदी में दो: "+text)
  return s or "इसके लिए Settings में API Key डालो।"
 if any(w in text for w in ["टॉर्च","फ्लैश","flash","torch","लाइट चालू","लाइट बंद"]): return "PERMIT:action:torch|कृष्णा, क्या जो तुमने कहा वो मैं करूँ? फ्लैश चालू करूँ? हाँ करो बोलो"
 if any(w in text for w in ["बैटरी","battery","चार्ज कितना","बैटरी कितनी"]): return "PERMIT:action:battery|कृष्णा, क्या मैं बैटरी देखकर बताऊँ? हाँ करो बोलो"
 if "वाइब्रेट" in text or "vibrate" in t: return "PERMIT:action:vibrate|कृष्णा, क्या मैं फोन वाइब्रेट करूँ? हाँ करो बोलो"
 m=re.search(r"(\d+)\s*(मिनट|minute)",text)
 if m and ("टाइमर" in text or "याद" in text or "timer" in t):
  return "PERMIT:action:timer"+m.group(1)+"|कृष्णा, क्या मैं "+m.group(1)+" मिनट का टाइमर लगाऊँ? हाँ करो बोलो"
 m=re.search(r"(\d{10})",text)
 if m and ("कॉल" in text or "call" in t):
  return "PERMIT:tel:"+m.group(1)+"|क्या मैं "+m.group(1)+" पर कॉल करूँ? हाँ या नहीं बोलो"
 if "google" in t or "गूगल" in text:
  q=re.sub(r"google|गूगल|पर|खोजो|search","",t).strip()
  return "PERMIT:https://www.google.com/search?q="+urllib.parse.quote(q)+"|क्या मैं Google पर खोजूँ? हाँ या नहीं बोलो"
 if "मेरा नाम" in text:
  return "ACTION:name"+text.split("मेरा नाम")[-1].replace("है","").strip()+"|नाम याद कर लिया"
 if "नोट" in text and "लिख" in text:
  return "ACTION:note"+text+"|नोट सेव कर लिया"
 if "शायरी" in text or "चुटकुला" in text or "joke" in t:
  r=gemini(P[who][4]+" एक छोटी हिंदी शायरी या चुटकुला सुनाओ, 2 लाइन।")
  return r or "चाँद ने कहा चाँदनी से, तुम कितनी प्यारी हो।"
 r=gemini(P[who][4]+" कोई गलत या खतरनाक काम कभी मत करो। हर काम से पहले अनुमति माँगो। जवाब हिंदी में 2-4 लाइन। यूज़र: "+text)
 return r or "समझ गई/गया। Settings में API Key डालो, फिर मैं हर बात का जवाब हिंदी में दूँगी/दूँगा।"
IMG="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"
HTML=r"""<!doctype html><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>ZOYA-X</title>
<style>body{background:#020617;color:#fff;font-family:sans-serif;text-align:center;margin:0}
#orb{width:170px;height:170px;margin:22px auto;border-radius:50%;background:radial-gradient(circle,var(--c),var(--c2) 55%,transparent 78%);box-shadow:0 0 80px var(--c);animation:p 1.8s infinite}
@keyframes p{50%{transform:scale(1.1);filter:brightness(1.5)}}
button{border:0;border-radius:20px;padding:10px 14px;margin:4px;font-weight:bold;background:#1e293b;color:#fff}
button.on{background:var(--c);color:#000}
#chat{max-width:620px;margin:10px auto;text-align:left;padding:0 12px;max-height:36vh;overflow:auto}
.m{padding:9px 13px;border-radius:15px;margin:7px 0;background:#1e293b;white-space:pre-wrap}
.me{background:#1d4ed8;margin-left:60px}
#bar{max-width:620px;margin:auto;display:flex;gap:6px;padding:0 12px 16px}
input{flex:1;padding:13px;border-radius:24px;border:1px solid #334155;background:#0f172a;color:#fff;font-size:16px}
#send,#mic{background:var(--c);color:#000}#gear{position:fixed;top:10px;right:10px}</style>
<button id=gear onclick="panel.style.display=panel.style.display=='block'?'none':'block'">⚙️ Settings</button>
<div id=panel style="display:none;max-width:620px;margin:50px auto 0;background:#0f172a;border:1px solid #334155;border-radius:16px;padding:16px;text-align:left">
<p><b>🔑 API Key डालो:</b></p><div style="display:flex;gap:6px"><input id=keyinp placeholder="यहाँ Gemini API Key पेस्ट करो"><button onclick="if(keyinp.value)fetch('/key',{method:'POST',body:keyinp.value.trim()}).then(()=>{alert('Key सेव हो गई कृष्णा');keyinp.value=''})">💾 Key सेव करो</button></div>
<p>🎙️ <b>मेरी आवाज़ सेव करो:</b> नीचे वाला बटन दबाकर ये लाइन ज़ोर से पढ़ो:</p>
<p style="background:#1e293b;padding:12px;border-radius:12px;font-size:19px">मैं किंग हूँ, मेरा नाम कृष्णा है, तुम मुझसे कृष्णा कहकर बात करोगी</p>
<button id=enroll>🎙️ ये लाइन पढ़ता हूँ, आवाज़ सेव करो</button>
<button onclick="localStorage.removeItem('myPitch');add('आवाज़ लॉक हटा दिया, अब सबकी सुनेगी')">🔓 आवाज़ लॉक हटाओ</button>
<p id=vstat></p><button onclick="speak('नमस्ते कृष्णा, मैं जोया हूँ, मेरी आवाज़ आ रही है?')">🔊 आवाज़ टेस्ट करो</button><p><b>♾️ हमेशा ऑन:</b> चालू करने पर जब तक तुम "ZOYA OFF" नहीं बोलोगे, बंद नहीं होगी।</p>
<button id=alwaysBtn onclick="always=!always;this.textContent=always?'♾️ हमेशा ऑन: चालू (बंद करने के लिए ZOYA OFF बोलो)':'♾️ हमेशा ऑन: बंद';
if(always){try{navigator.wakeLock.request('screen')}catch(e){} speak('कृष्णा, मैं हमेशा ऑन हूँ। बंद करना हो तो जोया ऑफ बोलना।',()=>listen())}">♾️ हमेशा ऑन: बंद</button>
<p><b>📱 Android Settings:</b></p><div>
<button onclick="ask('वाईफाई सेटिंग खोलो')">📶 WiFi</button><button onclick="ask('ब्लूटूथ सेटिंग खोलो')">🔵 Bluetooth</button>
<button onclick="ask('डिस्प्ले सेटिंग खोलो')">☀️ Display</button><button onclick="ask('आवाज़ सेटिंग खोलो')">🔊 Sound</button>
<button onclick="ask('बैटरी सेटिंग खोलो')">🔋 Battery</button><button onclick="ask('ऐप सेटिंग खोलो')">📱 Apps</button>
<button onclick="ask('एक्सेसिबिलिटी सेटिंग खोलो')">♿ Accessibility</button><button onclick="ask('डेवलपर सेटिंग खोलो')">🛠️ Developer</button></div>
<p><b>▶️ चैनल संभालो:</b></p><div>
<button onclick="ask('यूट्यूब स्टूडियो खोलो')">▶️ YouTube Studio</button>
<button onclick="ask('यूट्यूब अपलोड खोलो')">⬆️ वीडियो डालो</button>
<button onclick="ask('इंस्टाग्राम प्रोफाइल खोलो')">📷 Instagram प्रोफाइल</button>
<button onclick="ask('एक अच्छी सी रील बनाकर डालो')">🎬 रील बनाओ</button></div>
<p><b>👤 चारों नाम (चुनो):</b></p><div id=btns></div></div>
<img src="data:image/jpeg;base64,__IMG__" style="width:100%;max-width:720px;display:block;margin:0 auto"><h1 id=title>ZOYA</h1>
<div><button onclick="ask('फ्लैश चालू करो')">🔦 फ्लैश</button>
<button onclick="ask('यूट्यूब खोलो')">▶️ YouTube</button>
<button onclick="ask('इंस्टाग्राम खोलो')">📷 Instagram</button>
<button onclick="ask('बैटरी कितनी है')">🔋 बैटरी</button>
<button onclick="localStorage.removeItem('myPitch');add('आवाज़ लॉक हट गया')">🔓 लॉक हटाओ</button></div>
<button id=haan style="display:none;background:#22c55e;color:#000;font-size:20px;padding:14px 30px" onclick="ask('हाँ करो')">✅ हाँ करो</button><p id=status style="color:#facc15">स्थिति: तैयार</p><div id=chat></div>
<div id=bar><button id=mic style="display:none">🎙️</button><input id=inp placeholder="हिंदी में लिखो या बोलो"><button id=send>भेजो</button></div>
<button id=blueBtn style="position:fixed;bottom:20px;right:20px;width:76px;height:76px;border-radius:50%;background:#2563eb;color:#fff;font-size:15px;font-weight:bold;box-shadow:0 0 35px #2563eb;z-index:99;border:3px solid #93c5fd">🔵<br>ON</button>
<div style="height:90px"></div>
<script>
window.onerror=(m)=>{try{status.textContent="⚠️ एरर: "+m}catch(e){}};
let P=__P__,RATE={ZOYA:0.92,YASMEEN:1.08,JARVIS:0.98,ULTRON:0.82},cur="ZOYA",always=false,rec=null,pending=null,speaking=false,lastSaid='',pitches=[],stream=null;
function add(t,c){let d=document.createElement("div");d.className="m "+(c||"");d.textContent=t;chat.appendChild(d);chat.scrollTop=1e9}
function speak(t,done){speaking=true;lastSaid=t;if(rec)try{rec.stop()}catch(e){}
t=t.replace(/,/g,", ... ").replace(/।/g,"। ... ");
let u=new SpeechSynthesisUtterance(t);u.lang="hi-IN";u.pitch=P[cur][2];u.rate=RATE[cur];
let vs=speechSynthesis.getVoices().filter(v=>v.lang.startsWith("hi"));
let v=vs.find(v=>/female|swara|kalpana|google.*हिन्दी|हिन्दी/i.test(v.name))||vs[0];if(v)u.voice=v;
u.onend=()=>{speaking=false;setTimeout(()=>{if(done)done();else if(always)status.textContent="🔵 सुन रही हूँ कृष्णा, बोलो"},1000)};
speechSynthesis.cancel();speechSynthesis.speak(u)}
function setP(k){cur=k;document.documentElement.style.setProperty("--c",P[k][0]);
document.documentElement.style.setProperty("--c2",P[k][1]);title.textContent=k;
document.querySelectorAll("#btns button").forEach(b=>b.classList.toggle("on",b.textContent==k));
add(P[k][3]);speak(P[k][3])}
for(let k in P){let b=document.createElement("button");b.textContent=k;b.onclick=()=>setP(k);btns.appendChild(b)}
async function ask(t,voice){if(voice&&speaking)return;
 let _w=t.split(/\s+/),_l=(lastSaid||"").split(/\s+/);
 if(_w.length>2&&_w.filter(x=>_l.includes(x)).length/_w.length>0.6){status.textContent="🔇 ये मेरी अपनी आवाज़ थी, अनसुना किया";;return}
 add(t,"me");let low=t.toLowerCase();
if(pending){let url=pending;pending=null;haan.style.display="none";
 if(/हाँ|हां|haan|yes|करो|खोलो|ठीक है/.test(t)){add("ठीक है कृष्णा, कर रही हूँ।");speak("ठीक है कृष्णा");
  if(url.startsWith("action:"))doAction(url.slice(7));else window.open(url)}
 else{add("ठीक है, नहीं खोलती/खोलता।");speak("ठीक है, नहीं खोलती")}
 return}
if(/zoya off|जोया ऑफ|जोया बंद/i.test(t)){always=false;mic.textContent="🎙️ बोलो";add("ठीक है कृष्णा, ZOYA OFF। बुलाना हो तो माइक दबाना।");speak("ठीक है कृष्णा, बंद हो रही हूँ।");return}
if(t.includes("बंद हो जाओ")||low.includes("band ho jao")){
 always=false;mic.textContent="🎙️ बोलो";add("ठीक है, बंद हो रही/रहा हूँ। बुलाना हो तो माइक दबाना।");
 speak("ठीक है, बंद हो रही हूँ।");return}
if(t.includes("चुप हो जाओ")){speechSynthesis.cancel();add("चुप हूँ, पर सुन रही/रहा हूँ।");return}
let r=await fetch("/chat",{method:"POST",body:JSON.stringify({t:t,who:cur})}).then(r=>r.text());
if(r.startsWith("PERMIT:")){let p=r.slice(7).split("|");pending=p[0];haan.style.display="inline-block";add(p[1]);speak(p[1])}
else if(r.startsWith("DOWNLOAD:")){add("बन गई! फाइल डाउनलोड हो रही है।");speak("बन गई");
let a=document.createElement("a");a.href=URL.createObjectURL(new Blob([r.slice(9)],{type:"text/html"}));
a.download="meri_website.html";a.click();}
else if(r.startsWith("ACTION:")){let p=r.slice(7).split("|");add(p[1]);speak(p[1]);doAction(p[0])}
else{add(r);speak(r)}}
async function doAction(a){
 if(a=="torch"){try{let s=await navigator.mediaDevices.getUserMedia({video:{facingMode:{ideal:"environment"}}});
  let tr=s.getVideoTracks()[0];let vd=document.createElement("video");vd.srcObject=s;vd.muted=true;await vd.play();
  window._torch=!window._torch;window._ts=s;
  await tr.applyConstraints({advanced:[{torch:window._torch}]});
  let msg=window._torch?"🔦 फ्लैश चालू हो गई कृष्णा":"फ्लैश बंद हो गई कृष्णा";add(msg);speak(msg);
  if(!window._torch)s.getTracks().forEach(x=>x.stop())}
  catch(e){add("टॉर्च एरर: "+e.name+" — Chrome में कैमरा Allow करो। कुछ फोन में ब्राउज़र से फ्लैश नहीं जलती, ऐप बनने पर जलेगी।");speak("कृष्णा, फ्लैश नहीं जली। कैमरा अनुमति दो।")}}
 if(a=="battery"&&navigator.getBattery){let b=await navigator.getBattery();
  let msg="बैटरी "+Math.round(b.level*100)+" प्रतिशत है"+(b.charging?", चार्ज हो रही है":"");
  add(msg);speak(msg)}
 if(a=="vibrate")navigator.vibrate([300,100,300]);
 if(a.startsWith("timer"))setTimeout(()=>{add("⏰ समय हो गया!");speak("समय हो गया");navigator.vibrate([500,200,500])},+a.slice(5)*60000);
 if(a.startsWith("name"))localStorage.myName=a.slice(4);
 if(a.startsWith("note"))localStorage.myNote=(localStorage.myNote||"")+"\n"+a.slice(4);}
async function pitchTrack(){try{
 if(!stream)stream=await navigator.mediaDevices.getUserMedia({audio:true});
 let ctx=new AudioContext(),an=ctx.createAnalyser();an.fftSize=2048;
 ctx.createMediaStreamSource(stream).connect(an);let buf=new Float32Array(2048);
 (function loop(){an.getFloatTimeDomainData(buf);let best=0,bl=0;
  for(let lag=20;lag<400;lag++){let s=0;for(let i=0;i<1000;i++)s+=buf[i]*buf[i+lag];
   if(s>best){best=s;bl=lag}}
  if(best>0.01&&bl)pitches.push(ctx.sampleRate/bl);
  if(always||enrolling)requestAnimationFrame(loop);else ctx.close()})()}catch(e){}}
let enrolling=false;
enroll.onclick=async()=>{enrolling=true;pitches=[];vstat.textContent="🔴 अब लाइन पढ़ो कृष्णा... 6 सेकंड सुन रही हूँ";
 try{stream=await navigator.mediaDevices.getUserMedia({audio:true});pitchTrack();
 setTimeout(()=>{enrolling=false;stream.getTracks().forEach(x=>x.stop());stream=null;
  let p=pitches.filter(x=>x>60&&x<400).sort((a,b)=>a-b);
  if(p.length>5){let med=Math.round(p[p.length>>1]);localStorage.myPitch=med;
   vstat.textContent="✅ तुम्हारी आवाज़ सेव हो गई कृष्णा। अब सिर्फ तुम्हारी आवाज़ सुनेगी, किसी और की नहीं।";
   speak("तुम्हारी आवाज़ सेव हो गई कृष्णा। अब मैं सिर्फ तुम्हारी सुनूँगी।")}
  else vstat.textContent="आवाज़ साफ नहीं आई, फिर से पढ़ो।"},6000)}
 catch(e){vstat.textContent="माइक एरर: "+e.name}};
let engineOn=false,engStream=null,engCtx=null,segRec=null,segChunks=[],talking=false,silenceAt=0,clapWatch=false,lastClap=0,claps=0;
async function getStream(){if(!engStream)engStream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}});return engStream}
function analyserOf(s){engCtx=engCtx||new AudioContext();let an=engCtx.createAnalyser();an.fftSize=2048;
 engCtx.createMediaStreamSource(s).connect(an);return an}
async function clapLoop(){ // do taali = ON (sirf jab OFF ho)
 try{let s=await getStream(),an=analyserOf(s),buf=new Float32Array(2048),hot=false;
 clapWatch=true;status.textContent="👏 दो ताली बजाओ या नीला बटन दबाओ, मैं ऑन हो जाऊँगी";
 (function loop(){if(!clapWatch||engineOn)return;an.getFloatTimeDomainData(buf);
  let peak=0;for(let i=0;i<2048;i++)peak=Math.max(peak,Math.abs(buf[i]));
  let now=Date.now();
  if(peak>0.32&&!hot){hot=true;
   if(now-lastClap>250&&now-lastClap<1000){claps++}else claps=1;
   lastClap=now;status.textContent="👏 ताली "+claps+" सुनी";
   if(claps>=2){claps=0;clapWatch=false;startEngine();return}}
  if(peak<0.12)hot=false;
  requestAnimationFrame(loop)})()}catch(e){status.textContent="माइक एरर: "+e.name+" — Chrome में माइक Allow करो"}}
async function startEngine(){
 engineOn=true;always=true;clapWatch=false;
 blueBtn.innerHTML="🔴<br>OFF";blueBtn.style.background="#dc2626";
 status.textContent="🔵 ऑन हो गई कृष्णा! माइक जोड़ रही हूँ...";
 speak("कृष्णा, मैं ऑन हूँ। बोलो, क्या करूँ?");
 try{let s=await getStream();status.textContent="🔵 ऑन हूँ, माइक चालू है, बोलो कृष्णा...";vadLoop(s)}
 catch(e){status.textContent="⚠️ माइक नहीं मिला: "+e.name+" — Chrome के ⋮ मेनू → Settings → Site settings → Microphone → Allow करो। लिखकर भी बात कर सकते हो।";
  add("कृष्णा, मैं ऑन हूँ पर माइक नहीं मिला ("+e.name+")। Chrome में माइक Allow करो।")}}
function stopEngine(){engineOn=false;always=false;
 if(segRec&&segRec.state!="inactive")try{segRec.stop()}catch(e){}
 blueBtn.innerHTML="🔵<br>ON";blueBtn.style.background="#2563eb";
 status.textContent="बंद हूँ कृष्णा। नीला बटन या दो ताली से ऑन करो।";clapLoop()}
function vadLoop(s){let an=analyserOf(s),buf=new Float32Array(2048);
 (function loop(){if(!engineOn)return;an.getFloatTimeDomainData(buf);
  let rms=0;for(let i=0;i<2048;i++)rms+=buf[i]*buf[i];rms=Math.sqrt(rms/2048);
  if(!speaking&&rms>0.018&&!talking){talking=true;silenceAt=0;startSeg(s);
   status.textContent="🔴 सुन रही हूँ कृष्णा..."}
  if(talking){if(rms<0.010){if(!silenceAt)silenceAt=Date.now();
    else if(Date.now()-silenceAt>1200){talking=false;silenceAt=0;stopSeg()}}
   else silenceAt=0}
  requestAnimationFrame(loop)})()}
function startSeg(s){segChunks=[];segRec=new MediaRecorder(s);
 segRec.ondataavailable=e=>segChunks.push(e.data);
 segRec.onstop=async()=>{if(!engineOn)return;
  let mime=(segRec.mimeType||"audio/webm").split(";")[0];
  let blob=new Blob(segChunks,{type:mime});if(blob.size<3000)return;
  status.textContent="⏳ समझ रही हूँ कृष्णा...";
  let b64=await new Promise(r=>{let fr=new FileReader();fr.onload=()=>r(fr.result.split(",")[1]);fr.readAsDataURL(blob)});
  let t=await fetch("/voice",{method:"POST",body:JSON.stringify({audio:b64,mime:mime})}).then(r=>r.text()).catch(e=>"ERR:"+e);
  if(t=="NOKEY"){status.textContent="⚙️ Settings में API Key डालो, तभी आवाज़ समझूँगी";add("कृष्णा, आवाज़ समझने के लिए Settings में API Key डालो।");return}
  if(t.startsWith("ERR")||t.startsWith("Gemini error")){status.textContent="एरर: "+t;return}
  t=t.trim();if(!t)return;status.textContent="सुना: "+t;
  if(/zoya off|जोया ऑफ|जोया बंद|बंद हो जाओ/i.test(t)){add(t,"me");speak("ठीक है कृष्णा, बंद हो रही हूँ।",stopEngine);return}
  ask(t,true)};
 segRec.start()}
function stopSeg(){if(segRec&&segRec.state!="inactive")segRec.stop()}
function listen(){if(engineOn)return;startEngine()}
blueBtn.onclick=()=>{status.textContent="🔵 बटन दबा! ऑन कर रही हूँ कृष्णा...";engineOn?stopEngine():startEngine()};
document.addEventListener("click",function _c(){document.removeEventListener("click",_c);if(!engineOn)clapLoop()});
send.onclick=()=>{let t=inp.value.trim();inp.value="";if(t)ask(t)};
inp.onkeydown=e=>{if(e.key=="Enter")send.onclick()};
speechSynthesis.getVoices();speechSynthesis.onvoiceschanged=()=>speechSynthesis.getVoices();setP("ZOYA");
</script>
"""
class H(BaseHTTPRequestHandler):
 def log_message(self,*a): pass
 def do_GET(self):
  b=HTML.replace("__P__",json.dumps(P,ensure_ascii=False)).replace("__IMG__",IMG).encode()
  self.send_response(200);self.send_header("Content-Type","text/html; charset=utf-8")
  self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
 def do_POST(self):
  data=self.rfile.read(int(self.headers.get("Content-Length",0)))
  if self.path=="/voice":
   key=get_key()
   if not key: out="NOKEY".encode()
   else:
    d=json.loads(data)
    out=call_gemini([{"text":"इस ऑडियो में जो हिंदी बोला गया है, सिर्फ वही शब्द लिखो, कुछ और नहीं।"},
     {"inline_data":{"mime_type":d["mime"],"data":d["audio"]}}]).strip().encode()
  elif self.path=="/key":
   open(KEY,"w").write(data.decode().strip());out=b"ok"
  else:
   d=json.loads(data);out=reply(d["t"],d["who"]).encode()
  self.send_response(200);self.send_header("Content-Type","text/plain; charset=utf-8")
  self.send_header("Content-Length",str(len(out)));self.end_headers();self.wfile.write(out)
s=ThreadingHTTPServer(("127.0.0.1",8765),H)
print("ZOYA-X chalu: http://127.0.0.1:8765 (Chrome me kholo)")
threading.Timer(1,lambda:webbrowser.open("http://127.0.0.1:8765")).start()
s.serve_forever()