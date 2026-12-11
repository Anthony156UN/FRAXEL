import {spawn} from 'node:child_process';
import fs from 'node:fs';
import lighthouse from 'lighthouse';
import desktopConfig from 'lighthouse/core/config/desktop-config.js';
import {fileURLToPath} from 'node:url';
import {execFileSync} from 'node:child_process';
const root=fileURLToPath(new URL('../',import.meta.url));
const binary=process.env.CHROMIUM_PATH || execFileSync('python',['-c','from playwright.sync_api import sync_playwright; p=sync_playwright().start(); print(p.chromium.executable_path); p.stop()'],{encoding:'utf8'}).trim();
fs.mkdirSync(root+'/qa-resultados',{recursive:true});
const server=spawn('python',['-m','http.server','8777','--bind','127.0.0.1'],{cwd:root,stdio:'ignore'});
const chrome=spawn(binary,['--headless','--no-sandbox','--disable-dev-shm-usage','--remote-debugging-port=9333','--user-data-dir=/tmp/lh-fraxel-'+process.pid,'about:blank'],{stdio:'ignore'});
try {await new Promise(r=>setTimeout(r,2000));for(const mode of ['mobile','desktop']){
const flags={port:9333,hostname:'127.0.0.1',output:'json',onlyCategories:['performance','accessibility','best-practices','seo'],...(mode==='desktop'?{formFactor:'desktop',screenEmulation:{mobile:false,width:1350,height:940,deviceScaleFactor:1,disabled:false}}:{})};
const r=await lighthouse('http://127.0.0.1:8777/',{...flags,...(mode==='desktop'?{throttling:desktopConfig.settings.throttling}:{})},mode==='desktop'?desktopConfig:undefined);fs.writeFileSync(root+'/qa-resultados/lighthouse-'+mode+'.json',r.report);console.log(mode,JSON.stringify(Object.fromEntries(Object.entries(r.lhr.categories).map(([k,v])=>[k,v.score]))));
}}finally{chrome.kill();server.kill();}
