// Tests the short-answer matcher in index.html. Run: node data/answers/test_match.js
const fs=require('fs');
const app=fs.readFileSync('/home/user/sog-web/index.html','utf8');
const SSUF=eval(app.match(/const SSUF = (\[.*?\]);/)[1]);
eval(app.match(/function sstem\(w\) \{[\s\S]*?\n\}/)[0].replace('function sstem','global.sstem=function'));
eval(app.match(/\/\* ---------- Short answers: match[\s\S]*?\nasync function saLoad/)[0].replace(/async function saLoad$/,'')+';global.saBuild=saBuild;global.saMatch=saMatch;');
saBuild(JSON.parse(fs.readFileSync('/home/user/sog-web/data/answers/answers.json','utf8')));
const T=fs.readFileSync(__dirname+'/match_tests.txt','utf8').trim().split('\n');
let bad=0;
for(const line of T){ if(!line.trim()||line.startsWith('#'))continue; const [q,exp]=line.split('=>').map(s=>s.trim()); const m=saMatch(q); const got=m?m.a:'-'; const ok= exp==='-'? got==='-' : got.toLowerCase().includes(exp.toLowerCase()); if(!ok){bad++;console.log('FAIL',q,'| expected',exp,'| got',got, m?'('+m.q+')':'');} }
console.log('cases',T.filter(l=>l.trim()&&!l.startsWith('#')).length,'failed',bad);
