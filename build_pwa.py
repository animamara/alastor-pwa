#!/usr/bin/env python3
# Uso: python3 build_pwa.py Alastor_tracker.html -> scrive index.html e version.json in questa cartella
import sys,os,json,datetime
here=os.path.dirname(os.path.abspath(__file__))
src=sys.argv[1] if len(sys.argv)>1 else os.path.join(here,'..','Alastor_tracker.html')
ver=datetime.datetime.utcnow().strftime('%Y.%m.%d-%H%M')
h=open(src,encoding='utf-8').read()
tags='<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#120a1c"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Alastor"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><link rel="apple-touch-icon" href="icons/apple-touch-icon.png">'
js=r"""<script>(function(){var V='__VER__';
if('serviceWorker' in navigator&&location.protocol.startsWith('http'))addEventListener('load',function(){navigator.serviceWorker.register('sw.js')});
// numero di versione nella sezione Dati
function addVer(){if(document.getElementById('appver'))return;var hs=document.querySelectorAll('.box h3');for(var i=0;i<hs.length;i++){if(hs[i].textContent.trim()==='Dimensione del testo'){var b=document.createElement('div');b.className='box';b.id='appver';b.innerHTML='<h3>Versione app</h3><p class="mini">Versione installata: <b>'+V+'</b></p>';hs[i].parentNode.parentNode.insertBefore(b,hs[i].parentNode);return}}}
new MutationObserver(addVer).observe(document.documentElement,{childList:true,subtree:true});
// barra fissa in alto quando c'è una versione più recente
function bar(){if(document.getElementById('updbar'))return;var d=document.createElement('div');d.id='updbar';d.setAttribute('style','position:fixed;top:0;left:0;right:0;z-index:99999;background:#5b3a8c;color:#fff;padding:10px 12px;display:flex;gap:10px;align-items:center;justify-content:center;font:600 15px system-ui;box-shadow:0 2px 8px #0008;padding-top:max(10px,env(safe-area-inset-top))');d.innerHTML='<span>Nuova versione disponibile</span><button style="font:inherit;padding:6px 14px;border-radius:8px;border:0;background:#fff;color:#2a1450">Ricarica</button>';d.querySelector('button').onclick=function(){location.reload()};document.body.appendChild(d)}
function chk(){if(!location.protocol.startsWith('http'))return;fetch('version.json?_='+Date.now(),{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){if(j&&j.version&&j.version!==V)bar()}).catch(function(){})}
addEventListener('load',chk);document.addEventListener('visibilitychange',function(){if(!document.hidden)chk()});setInterval(chk,600000);
})()</script>""".replace('__VER__',ver)
h=h.replace('<title>',tags+'<title>',1).replace('</body>',js+'</body>',1)
open(os.path.join(here,'index.html'),'w',encoding='utf-8').write(h)
json.dump({'version':ver},open(os.path.join(here,'version.json'),'w'))
print(ver)
