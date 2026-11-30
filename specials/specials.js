/* 필살기 쇼케이스 엔진 v1.0 (2026-11-30)
   SPX.mount(element, {base:"", lang:"ko", who:"all", chips:true})
   - 필살기 화면: images/specials/{who}/{ID}_showcase.webp 가 있으면 그 그림, 없으면 프레임으로 합성한 임시 화면
   - 동적 화면: 동작 시트 프레임 8장을 궤적을 따라 움직이며 잔상·충격 효과를 그린다
   데이터: specials-data.js (build_specials.py 가 만든다) */
(function(){
"use strict";
var D=window.SPX_DATA; if(!D){console.warn("SPX_DATA missing");return;}
var W=960,H=540,GY=446;
var UI={
 title:{ko:"필살기 쇼케이스",en:"Special-Move Showcase",zh:"必杀技展示",ja:"必殺技ショーケース",uz:"Maxsus zarbalar ko'rgazmasi",ru:"Витрина суперприёмов",vi:"Trưng bày tuyệt chiêu"},
 lede:{ko:"캐릭터마다 필살기 3개. 왼쪽은 한 장에 담은 필살기 화면, 오른쪽은 프레임을 궤적 따라 움직이는 동적 화면입니다. 커맨드는 캐릭터가 보는 쪽 기준입니다.",en:"Three special moves per character. Left: the showcase image of the move. Right: the dynamic screen that moves the frames along the path. Commands follow the character's facing.",zh:"每个角色3个必杀技。左边是一张图的必杀技画面，右边是让帧沿轨迹移动的动态画面。指令以角色朝向为准。",ja:"キャラクターごとに必殺技3つ。左は一枚にまとめた必殺技画面、右はフレームを軌跡に沿って動かす動的画面です。コマンドはキャラクターの向き基準です。",uz:"Har bir personajda 3 ta maxsus zarba. Chapda — zarbaning bitta rasmi, o'ngda — kadrlar yo'l bo'ylab harakatlanadigan dinamik ekran. Buyruqlar personaj qaragan tomonga ko'ra.",ru:"По три суперприёма у каждого. Слева — витринная картинка приёма, справа — динамический экран, где кадры движутся по траектории. Команды даны по направлению взгляда персонажа.",vi:"Mỗi nhân vật 3 tuyệt chiêu. Bên trái là hình trưng bày, bên phải là màn hình động cho khung hình chạy theo quỹ đạo. Lệnh tính theo hướng nhân vật nhìn."},
 all:{ko:"전체",en:"All",zh:"全部",ja:"すべて",uz:"Hammasi",ru:"Все",vi:"Tất cả"},
 showcase:{ko:"필살기 화면",en:"Showcase",zh:"必杀技画面",ja:"必殺技画面",uz:"Ko'rgazma",ru:"Витрина",vi:"Màn tuyệt chiêu"},
 dynamic:{ko:"동적 화면",en:"Dynamic",zh:"动态画面",ja:"動的画面",uz:"Dinamik ekran",ru:"Динамика",vi:"Màn hình động"},
 play:{ko:"▶ 재생",en:"▶ Play",zh:"▶ 播放",ja:"▶ 再生",uz:"▶ Ijro",ru:"▶ Пуск",vi:"▶ Phát"},
 pause:{ko:"⏸ 멈춤",en:"⏸ Pause",zh:"⏸ 暂停",ja:"⏸ 停止",uz:"⏸ To'xtatish",ru:"⏸ Пауза",vi:"⏸ Dừng"},
 slow:{ko:"느리게",en:"Slow",zh:"慢放",ja:"スロー",uz:"Sekin",ru:"Медленно",vi:"Chậm"},
 ghost:{ko:"잔상",en:"Afterimage",zh:"残影",ja:"残像",uz:"Iz",ru:"Шлейф",vi:"Bóng mờ"},
 again:{ko:"⟲ 처음부터",en:"⟲ Restart",zh:"⟲ 重来",ja:"⟲ 最初から",uz:"⟲ Boshidan",ru:"⟲ Сначала",vi:"⟲ Từ đầu"},
 gen:{ko:"Genspark 그림",en:"Genspark image",zh:"Genspark 图片",ja:"Genspark 画像",uz:"Genspark rasmi",ru:"Картинка Genspark",vi:"Ảnh Genspark"},
 comp:{ko:"프레임으로 합성한 임시 화면 · 그림 준비 중",en:"Temporary composite from frames · image in progress",zh:"用帧合成的临时画面 · 图片准备中",ja:"フレーム合成の仮画面・画像準備中",uz:"Kadrlardan vaqtinchalik kompozitsiya · rasm tayyorlanmoqda",ru:"Временный коллаж из кадров · картинка готовится",vi:"Ảnh ghép tạm từ khung hình · đang chuẩn bị ảnh"},
 temp:{ko:"임시 프레임 {s} 재생 중 · {id} 시트 준비 중",en:"Playing stand-in frames {s} · sheet {id} in progress",zh:"正在播放临时帧 {s} · {id} 图表准备中",ja:"仮フレーム {s} を再生中・{id} シート準備中",uz:"Vaqtinchalik {s} kadrlari · {id} varag'i tayyorlanmoqda",ru:"Временные кадры {s} · лист {id} готовится",vi:"Đang phát khung tạm {s} · đang chuẩn bị {id}"},
 prompt:{ko:"Genspark 프롬프트 · 필살기 화면",en:"Genspark prompt · showcase",zh:"Genspark 提示词 · 必杀技画面",ja:"Genspark プロンプト・必殺技画面",uz:"Genspark prompti · ko'rgazma",ru:"Промпт Genspark · витрина",vi:"Prompt Genspark · trưng bày"},
 sprompt:{ko:"Genspark 프롬프트 · 동작 시트(8프레임)",en:"Genspark prompt · motion sheet (8 frames)",zh:"Genspark 提示词 · 动作图（8帧）",ja:"Genspark プロンプト・動作シート（8フレーム）",uz:"Genspark prompti · harakat varag'i (8 kadr)",ru:"Промпт Genspark · лист движений (8 кадров)",vi:"Prompt Genspark · bảng động tác (8 khung)"},
 refs:{ko:"첨부할 참고 그림",en:"Reference images to attach",zh:"需附上的参考图",ja:"添付する参考画像",uz:"Biriktiriladigan namuna rasmlar",ru:"Прикрепить референсы",vi:"Ảnh tham khảo đính kèm"},
 save:{ko:"저장 이름",en:"Save as",zh:"保存为",ja:"保存名",uz:"Saqlash nomi",ru:"Сохранить как",vi:"Lưu tên"},
 copy:{ko:"복사",en:"Copy",zh:"复制",ja:"コピー",uz:"Nusxa",ru:"Копировать",vi:"Sao chép"},
 copied:{ko:"복사됨",en:"Copied",zh:"已复制",ja:"コピー済み",uz:"Nusxalandi",ru:"Скопировано",vi:"Đã chép"},
 hold:{ko:"모으기",en:"hold",zh:"蓄力",ja:"タメ",uz:"ushlab tur",ru:"зажать",vi:"giữ"},
 mash:{ko:"연타",en:"mash",zh:"连打",ja:"連打",uz:"tez-tez",ru:"быстро жать",vi:"bấm liên tục"},
 LP:{ko:"약손",en:"LP",zh:"轻拳",ja:"弱P",uz:"yengil qo'l",ru:"лёгкий удар рукой",vi:"Đấm nhẹ"},
 HP:{ko:"강손",en:"HP",zh:"重拳",ja:"強P",uz:"kuchli qo'l",ru:"сильный удар рукой",vi:"Đấm mạnh"},
 LK:{ko:"약발",en:"LK",zh:"轻脚",ja:"弱K",uz:"yengil oyoq",ru:"лёгкий удар ногой",vi:"Đá nhẹ"},
 HK:{ko:"강발",en:"HK",zh:"重脚",ja:"強K",uz:"kuchli oyoq",ru:"сильный удар ногой",vi:"Đá mạnh"},
 cmd:{ko:"커맨드",en:"Command",zh:"指令",ja:"コマンド",uz:"Buyruq",ru:"Команда",vi:"Lệnh"},
 dynAria:{ko:"{n} 동적 화면",en:"{n} dynamic screen",zh:"{n} 动态画面",ja:"{n} 動的画面",uz:"{n} dinamik ekran",ru:"{n}: динамический экран",vi:"{n} màn hình động"},
 showAria:{ko:"{n} 필살기 화면",en:"{n} showcase",zh:"{n} 必杀技画面",ja:"{n} 必殺技画面",uz:"{n} ko'rgazmasi",ru:"{n}: витрина",vi:"{n} trưng bày"}
};
var ANG={right:{d:90,df:45,f:0,b:180,db:135,u:-90,"b*":180},left:{d:90,df:135,f:180,b:0,db:45,u:-90,"b*":0}};
function arrow(deg){return '<svg viewBox="-12 -12 24 24" width="1em" height="1em" aria-hidden="true"><g transform="rotate('+deg+')"><path d="M-9 -2.6H2.5V-7.5L10 0L2.5 7.5V2.6H-9Z" fill="currentColor" stroke="#fff8e6" stroke-width="1.6" paint-order="stroke"/></g></svg>'}
var ARW={right:{d:"↓",df:"↘",f:"→",b:"←",db:"↙",u:"↑","b*":"←"},left:{d:"↓",df:"↙",f:"←",b:"→",db:"↘",u:"↑","b*":"→"}};
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;")}
function pick(o,l){return o?(o[l]!=null?o[l]:(o.en!=null?o.en:o.ko)):""}
function fill(s,v){return s.replace(/\{(\w+)\}/g,function(_,k){return v[k]!=null?v[k]:""})}
function clamp(x,a,b){return x<a?a:x>b?b:x}
function eo(t){t=clamp(t,0,1);return 1-(1-t)*(1-t)}
function eio(t){t=clamp(t,0,1);return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}

/* ---- 궤적: 진행률 p(0..1) → 앞쪽 거리 dx, 위쪽 dy(음수가 위) ---- */
var PATH={
 step:function(p){return [130*eo(p/.5),0]},
 rush:function(p){return [430*eio(p/.78),0]},
 arc:function(p){var dx=470*clamp(p/.78,0,1),dy=0;if(p<.3)dy=-230*Math.sin(p/.3*Math.PI/2);else if(p<.72)dy=-230*(1-(p-.3)/.42);return [dx,dy]},
 counter:function(p){if(p<.3)return [-70*eo(p/.3),0];if(p<.66)return [-70+330*eo((p-.3)/.36),0];return [260,0]},
 barrage:function(p){var j=(p>.2&&p<.85)?6*Math.sin(p*90):0;return [70*eo(p/.2)+j,0]},
 spin:function(p){return [0,0]},
 projectile:function(p){return [50*eo(p/.4),0]},
 rise_dive:function(p){if(p<.35)return [0,-260*eo(p/.35)];if(p<.45)return [0,-260];if(p<.72){var t=(p-.45)/.27;return [380*t,-260*(1-t)]}return [380,0]}
};

/* ---- 종이 배경 (한 번만 만든다) ---- */
var PAPER=null;
function paper(){if(PAPER)return PAPER;var c=document.createElement("canvas");c.width=W;c.height=H;var x=c.getContext("2d");
 x.fillStyle="#efe4cf";x.fillRect(0,0,W,H);var r=1234567;function rnd(){r=(r*16807)%2147483647;return r/2147483647}
 for(var i=0;i<5200;i++){var a=rnd();x.fillStyle=a<.5?"rgba(120,90,50,.06)":"rgba(255,255,255,.18)";x.fillRect(rnd()*W|0,rnd()*H|0,2,2)}
 var g=x.createRadialGradient(W/2,H/2,H*.35,W/2,H/2,W*.7);g.addColorStop(0,"rgba(0,0,0,0)");g.addColorStop(1,"rgba(90,60,20,.12)");x.fillStyle=g;x.fillRect(0,0,W,H);
 PAPER=c;return c}

/* ---- 그리기 도구 ---- */
function star(x,cx,cy,r,spikes,col,alpha,rot){x.save();x.globalAlpha=alpha;x.translate(cx,cy);x.rotate(rot||0);x.beginPath();
 for(var i=0;i<spikes*2;i++){var rr=i%2?r*.42:r*(i%4?1:.78),a=i*Math.PI/spikes;x.lineTo(Math.cos(a)*rr,Math.sin(a)*rr)}x.closePath();
 x.fillStyle=col;x.fill();x.lineWidth=3;x.strokeStyle="rgba(29,26,34,.55)";x.stroke();
 x.beginPath();for(i=0;i<spikes*2;i++){rr=i%2?r*.2:r*.5;a=i*Math.PI/spikes+.2;x.lineTo(Math.cos(a)*rr,Math.sin(a)*rr)}x.closePath();x.fillStyle="#fffbe8";x.fill();x.restore()}
function sandbag(x,sx,wob,t){x.save();x.translate(sx,GY);x.rotate(wob*Math.sin(t*.025)*.18);
 x.fillStyle="rgba(60,40,20,.18)";x.beginPath();x.ellipse(0,4,46,9,0,0,Math.PI*2);x.fill();
 x.fillStyle="#c9a36b";x.strokeStyle="#1d1a22";x.lineWidth=4;x.beginPath();x.moveTo(-34,0);x.lineTo(-34,-130);x.quadraticCurveTo(-34,-158,0,-158);x.quadraticCurveTo(34,-158,34,-130);x.lineTo(34,0);x.closePath();x.fill();x.stroke();
 x.fillStyle="#a7834f";x.fillRect(-34,-96,68,10);x.fillRect(-34,-40,68,10);x.strokeRect(-34,-96,68,10);x.strokeRect(-34,-40,68,10);
 x.beginPath();x.moveTo(0,-158);x.lineTo(0,-200);x.stroke();x.restore()}
function shadow(x,cx,dy,s){var k=clamp(1+dy/300,.35,1);x.fillStyle="rgba(60,40,20,"+(.22*k).toFixed(3)+")";x.beginPath();x.ellipse(cx,GY+2,58*s*k,10*s*k,0,0,Math.PI*2);x.fill()}
function cup(x,cx,cy,col){x.save();x.translate(cx,cy);x.fillStyle="#fff";x.strokeStyle="#1d1a22";x.lineWidth=3;x.beginPath();x.moveTo(-14,-10);x.lineTo(14,-10);x.lineTo(10,10);x.lineTo(-10,10);x.closePath();x.fill();x.stroke();
 x.beginPath();x.arc(17,0,6,-Math.PI/2,Math.PI/2);x.stroke();x.fillStyle=col;x.fillRect(-12,-6,24,5);x.restore()}
function bolt(x,cx,top,bot,col,seed){x.save();x.strokeStyle=col;x.lineWidth=10;x.lineJoin="miter";x.shadowColor="#fff6c0";x.shadowBlur=18;x.beginPath();var y=top,px=cx,i=0;x.moveTo(px,y);
 while(y<bot){y+=34;px=cx+((i++%2)?22:-22)+((seed*7+i*13)%9-4);x.lineTo(px,Math.min(y,bot))}x.stroke();x.lineWidth=4;x.strokeStyle="#fffbe8";x.shadowBlur=0;x.stroke();x.restore()}

/* ---- 한 필살기 ---- */
function Move(m,o){var self=this;this.m=m;this.o=o;this.d=m.facing==="left"?-1:1;var ch=D.chars[m.who];this.sc=ch.scale;
 this.x0=this.d>0?190:770;this.sbx=this.x0+this.d*600;
 this.frames=[];this.fs=m.frame_size;this.gy=m.ground_y;this.temp=false;this.ready=false;
 this.load(m.frames,function(ok){if(ok){self.ready=true;self.onready&&self.onready()}else if(m.stand_in){self.temp=true;self.fs=m.stand_in.frame_size;self.gy=m.stand_in.ground_y;self.load(m.stand_in.frames,function(ok2){self.ready=ok2;self.onready&&self.onready()})}else{self.onready&&self.onready()}});
}
Move.prototype.load=function(list,cb){var self=this,left=list.length,bad=false,arr=[];list.forEach(function(src,i){var im=new Image();im.decoding="async";
 im.onload=function(){arr[i]=im;if(--left===0)done()};im.onerror=function(){bad=true;if(--left===0)done()};im.src=self.o.base+src});
 function done(){if(!bad){self.frames=arr;if(!self.fs){self.fs=[arr[0].naturalWidth,arr[0].naturalHeight];self.gy=self.fs[1]}}cb(!bad)}};
Move.prototype.pos=function(p){var r=(PATH[this.m.path]||PATH.step)(p);return {x:this.x0+this.d*r[0]*this.sc,dy:r[1]*(this.sc<.7?.9:1)}};
Move.prototype.drawChar=function(x,fi,cx,dy,alpha){var im=this.frames[fi];if(!im)return;var fs=this.fs,gy=this.gy||fs[1];var s=250*this.sc/fs[1];
 x.save();x.globalAlpha=alpha;x.imageSmoothingEnabled=false;x.drawImage(im,cx-fs[0]*s/2,GY+dy-gy*s,fs[0]*s,fs[1]*s);x.restore()};
Move.prototype.handPt=function(cx,dy){return {x:cx+this.d*92*this.sc,y:GY+dy-128*this.sc}};

/* 필살기 화면(합성) */
Move.prototype.drawStatic=function(x){var m=this.m,self=this;x.clearRect(0,0,W,H);x.drawImage(paper(),0,0);sandbag(x,this.sbx,0,0);
 if(!this.ready)return;var keys=m.keys,n=keys.length,pts=keys.map(function(k,i){var p=(k-.5)/8,q=self.pos(p);var lin=self.x0+self.d*(i/(n-1))*440;return {k:k,p:p,x:(m.path==="spin"||m.path==="projectile")?self.x0+self.d*(i/(n-1))*300:lin*.75+q.x*.25,dy:q.dy}});
 // 궤적 띠
 x.save();x.lineCap="round";for(var w=0;w<3;w++){x.strokeStyle=m.color;x.globalAlpha=.16+w*.08;x.lineWidth=46-w*14;x.beginPath();
  pts.forEach(function(q,i){var y=GY+q.dy-110*self.sc;if(!i)x.moveTo(q.x,y);else{var pr=pts[i-1];x.quadraticCurveTo((pr.x+q.x)/2,Math.min(GY+pr.dy,GY+q.dy)-150*self.sc,q.x,y)}});x.stroke()}x.restore();
 pts.forEach(function(q){if(q.dy>-40)shadow(x,q.x,q.dy,self.sc)});
 var hp=null,hi=pts.length-1;pts.forEach(function(q,i){if(q.k>=m.hit&&!hp){hp=q;hi=i}});hp=hp||pts[hi];
 pts.forEach(function(q,i){if(i<=hi)self.drawChar(x,q.k-1,q.x,q.dy,1)});var h=this.handPt(hp.x,hp.dy);
 if(m.path==="projectile"){var mx=(h.x+this.sbx)/2;this.proj(x,mx,h.y,1,0);star(x,this.sbx,GY-100,78,12,m.color,.95,.3)}
 else if(m.fx==="bolt"){bolt(x,h.x+this.d*90,0,GY,m.color,3);star(x,h.x+this.d*90,GY-14,70,12,m.color,.95,0)}
 else{star(x,h.x+this.d*20,h.y,82,12,m.color,.95,.2);if(m.fx==="gold")this.ring(x,h.x,h.y,120,.6)}
 if(m.fx==="dust"||m.fx==="clones")for(var i=0;i<14;i++){var a=i*2.39;x.fillStyle=i%3?m.color:"#fff";x.fillRect(h.x+Math.cos(a)*(30+i*6)-4,h.y+Math.sin(a)*(20+i*4)-4,8,8)}
 pts.forEach(function(q,i){if(i>hi)self.drawChar(x,q.k-1,q.x,q.dy,1)})};
Move.prototype.ring=function(x,cx,cy,r,a){x.save();x.globalAlpha=a;x.strokeStyle=this.m.color;x.lineWidth=8;x.beginPath();x.arc(cx,cy,r,0,Math.PI*2);x.stroke();x.lineWidth=3;x.strokeStyle="#fff";x.stroke();x.restore()};
Move.prototype.proj=function(x,px,py,a,t){var m=this.m,d=this.d;x.save();x.globalAlpha=a;
 if(m.fx==="wave"){for(var i=0;i<3;i++){x.strokeStyle=m.color;x.lineWidth=10-i*2;x.beginPath();x.arc(px-d*i*34,py,46+i*10,d>0?-1.1:Math.PI-1.1,d>0?1.1:Math.PI+1.1);x.stroke()}}
 else if(m.fx==="tray"){x.translate(px,py);x.rotate(t*.02);x.fillStyle="#d7dfea";x.strokeStyle="#1d1a22";x.lineWidth=4;x.beginPath();x.ellipse(0,0,40,14,0,0,Math.PI*2);x.fill();x.stroke();x.strokeStyle="#fff";x.beginPath();x.ellipse(0,-2,26,7,0,0,Math.PI*2);x.stroke()}
 else if(m.fx==="cups"){for(i=0;i<3;i++)cup(x,px-d*i*46,py+Math.sin(t*.01+i)*6,m.color)}
 else if(m.fx==="beads"){for(i=0;i<5;i++){x.fillStyle=m.color;x.strokeStyle="#1d1a22";x.lineWidth=3;x.beginPath();x.ellipse(px-d*i*22,py+(i%2?8:-8),11,8,0,0,Math.PI*2);x.fill();x.stroke()}}
 else if(m.fx==="beams"){for(i=0;i<5;i++){x.strokeStyle=m.color;x.lineWidth=5;x.beginPath();x.moveTo(px-d*200,py-24+i*12);x.lineTo(px,py-24+i*12);x.stroke();x.strokeStyle="#fff";x.lineWidth=1.5;x.stroke()}}
 else{star(x,px,py,30,8,m.color,1,t*.01)}
 x.restore()};

/* 동적 화면 상태 */
Move.prototype.reset=function(){this.t=0;this.fx=[];this.hist=[];this.ghost=[];this.lastG=-1;this.shake=0;this.wob=0;this.fired={};this.projs=[]};
Move.prototype.step=function(dt,o){var m=this.m,fd=o.slow?300:115,n=8,tot=n*fd,end=tot+650,loop=end+450;this.t+=dt;if(this.t>loop)this.reset();
 var t=this.t,p=clamp(t/tot,0,1),fi=Math.min(n-1,Math.floor(t/fd)),q=this.pos(p),h=this.handPt(q.x,q.dy),d=this.d,self=this;
 this.cur={fi:fi,x:q.x,dy:q.dy,p:p};
 if(t-this.lastG>(o.slow?150:60)&&t<tot){this.ghost.push({fi:fi,x:q.x,dy:q.dy,a:1});this.lastG=t;if(this.ghost.length>6)this.ghost.shift()}
 this.ghost.forEach(function(g){g.a-=dt/(o.slow?900:420)});this.ghost=this.ghost.filter(function(g){return g.a>0});
 if(t<tot){this.hist.push({x:q.x,y:GY+q.dy-110*this.sc,a:1});}this.hist.forEach(function(z){z.a-=dt/360});this.hist=this.hist.filter(function(z){return z.a>0});
 function once(k,f){if(!self.fired[k]){self.fired[k]=1;f()}}
 function boom(x0,y0,r,big){self.fx.push({k:"star",x:x0,y:y0,r:r,age:0,life:big?420:260,rot:Math.random()});if(big){self.fx.push({k:"ring",x:x0,y:y0,age:0,life:380});self.shake=big?10:4}
  for(var i=0;i<(big?14:6);i++){var a=Math.random()*6.28,s=.25+Math.random()*.45;self.fx.push({k:"px",x:x0,y:y0,vx:Math.cos(a)*s,vy:Math.sin(a)*s-.15,age:0,life:500,c:i%3?m.color:"#fff"})}
  if(Math.abs(x0-self.sbx)<150)self.wob=1}
 var hitT=(m.hit-1)*fd;
 // 모으기 효과
 if(fi<m.hit-1&&t<hitT&&(m.fx==="flame"||m.fx==="gold"||m.fx==="wave"||m.fx==="bolt")&&Math.random()<dt/40)this.fx.push({k:"px",x:h.x+(Math.random()-.5)*30,y:h.y+(Math.random()-.5)*20,vx:(Math.random()-.5)*.05,vy:-.12-Math.random()*.1,age:0,life:420,c:Math.random()<.3?"#fff":m.color});
 if(m.fx==="gold"&&t>hitT-2*fd&&t<hitT)once("guard",function(){self.fx.push({k:"ring",x:q.x,y:GY+q.dy-110*self.sc,age:0,life:2*fd,grow:-1})});
 if(t>=hitT){
  if(m.path==="projectile"){var groups=m.fx==="beads"?3:1;for(var g=0;g<groups;g++)(function(g){if(t>=hitT+g*fd)once("p"+g,function(){self.projs.push({x:h.x,y:h.y+(g-1)*14,v:(m.fx==="beams"?1.4:.8)*d,age:0})})})(g)}
  else if(m.fx==="bolt")once("bolt",function(){self.fx.push({k:"bolt",x:h.x+d*90,age:0,life:420,seed:(Math.random()*9)|0});boom(h.x+d*90,GY-14,80,true)});
  else if(m.path==="barrage"){for(var b=0;b<4;b++)(function(b){if(t>=hitT+b*fd*.8)once("b"+b,function(){var hp=self.handPt(self.cur.x,self.cur.dy);boom(hp.x+d*10,hp.y+(b%2?-26:22),b===3?82:42,b===3)})})(b)}
  else once("hit",function(){boom(h.x+d*20,h.y,86,true);if(m.fx==="slash")self.fx.push({k:"slash",x:h.x,y:h.y,age:0,life:300})});
 }
 this.projs.forEach(function(pj){pj.x+=pj.v*dt;pj.age+=dt;if(!pj.done&&((d>0&&pj.x>=self.sbx-30)||(d<0&&pj.x<=self.sbx+30))){pj.done=true;boom(self.sbx,GY-100,m.fx==="beads"?48:84,m.fx!=="beads")}});
 this.projs=this.projs.filter(function(pj){return !pj.done});
 this.fx.forEach(function(f){f.age+=dt;if(f.k==="px"){f.x+=f.vx*dt;f.y+=f.vy*dt;f.vy+=.0006*dt}});this.fx=this.fx.filter(function(f){return f.age<f.life});
 this.shake*=Math.pow(.86,dt/16);this.wob*=Math.pow(.985,dt/16)};
Move.prototype.drawDyn=function(x,o){var m=this.m,self=this,c=this.cur;x.save();x.clearRect(0,0,W,H);
 var sx=(Math.random()-.5)*this.shake,sy=(Math.random()-.5)*this.shake;x.translate(sx,sy);x.drawImage(paper(),-10,-10,W+20,H+20);
 sandbag(x,this.sbx,this.wob,this.t);if(!this.ready||!c){x.restore();return}
 // 궤적 띠
 if(this.hist.length>2){x.save();x.lineCap="round";x.lineJoin="round";for(var i=1;i<this.hist.length;i++){var a=this.hist[i-1],b=this.hist[i];x.strokeStyle=m.color;x.globalAlpha=.32*b.a;x.lineWidth=8+30*b.a;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke()}x.restore()}
 shadow(x,c.x,c.dy,this.sc);
 if(o.ghost){this.ghost.forEach(function(g,i){var al=g.a*.38;if(m.fx==="clones")al=(i%2&&Math.random()<.5)?0:g.a*.5;if(Math.abs(g.x-c.x)>6||Math.abs(g.dy-c.dy)>6)self.drawChar(x,g.fi,g.x,g.dy,al)})}
 this.drawChar(x,c.fi,c.x,c.dy,1);
 this.projs.forEach(function(pj){self.proj(x,pj.x,pj.y,1,pj.age)});
 this.fx.forEach(function(f){var k=f.age/f.life;
  if(f.k==="star")star(x,f.x,f.y,f.r*(.45+.75*eo(k*1.6)),12,m.color,1-k*k,f.rot+k*.4);
  else if(f.k==="ring"){if(f.grow===-1)self.ring(x,f.x,f.y,90-40*k,.7*(1-k));else self.ring(x,f.x,f.y,30+140*eo(k),.8*(1-k))}
  else if(f.k==="px"){x.globalAlpha=1-k;x.fillStyle=f.c;x.fillRect(f.x-4,f.y-4,8,8);x.globalAlpha=1}
  else if(f.k==="slash"){x.save();x.globalAlpha=1-k;x.strokeStyle="#fff";x.lineWidth=14*(1-k)+2;x.beginPath();x.arc(f.x-self.d*30,f.y+10,80,self.d>0?-1.3:Math.PI-1.8,self.d>0?1.0:Math.PI+1.3);x.stroke();x.strokeStyle=m.color;x.lineWidth=5;x.stroke();x.restore()}
  else if(f.k==="bolt"){x.save();x.globalAlpha=1-k;bolt(x,f.x,0,GY,m.color,f.seed);x.restore()}});
 x.restore()};

/* ---- 화면 만들기 ---- */
var ACTIVE=[],RAF=0,LAST=0;
function loop(ts){var dt=LAST?Math.min(50,ts-LAST):16;LAST=ts;ACTIVE.forEach(function(c){if(c.playing&&c.visible){c.mv.step(dt,c.opt);c.mv.drawDyn(c.ctx,c.opt)}});RAF=requestAnimationFrame(loop)}
function ensureLoop(){if(!RAF)RAF=requestAnimationFrame(loop)}
var IO=("IntersectionObserver" in window)?new IntersectionObserver(function(es){es.forEach(function(e){var c=e.target.__spx;if(c)c.visible=e.isIntersecting})},{rootMargin:"120px"}):null;

function cmdHTML(m,L){var a=ANG[m.facing],out="";var A=ARW[m.facing];
 if(m.rep)out='<span class="spx-btn spx-'+m.btn.charAt(1).toLowerCase()+'">'+esc(pick(UI[m.btn],L))+'</span><span class="spx-mash">×5 '+esc(pick(UI.mash,L))+'</span>';
 else{out=m.cmd.map(function(k){return k==="b*"?'<span class="spx-arw spx-holdk" title="'+A[k]+'">'+arrow(a[k])+'<small>'+esc(pick(UI.hold,L))+'</small></span>':'<span class="spx-arw" title="'+A[k]+'">'+arrow(a[k])+'</span>'}).join("")+'<span class="spx-plus">+</span><span class="spx-btn spx-'+m.btn.charAt(1).toLowerCase()+'">'+esc(pick(UI[m.btn],L))+'</span>'}
 return out}

function card(m,o){var L=o.lang,ch=D.chars[m.who],nm=pick(m.name,L),cn=pick(ch.name,L);
 var el=document.createElement("article");el.className="spx-card";el.id="spx-"+m.id;el.style.setProperty("--spx",m.color);
 var corner=m.facing==="left"?"spx-tr":"spx-tl";
 el.innerHTML='<header class="spx-hd"><span class="spx-id">'+m.id+'</span><h3>'+esc(nm)+'</h3><span class="spx-who">'+esc(cn)+'</span></header>'+
 '<div class="spx-views"><figure class="spx-view"><div class="spx-stage"><canvas class="spx-st" width="'+W+'" height="'+H+'" role="img" aria-label="'+esc(fill(pick(UI.showAria,L),{n:nm}))+'"></canvas><div class="spx-cmdov '+corner+'" aria-label="'+esc(pick(UI.cmd,L))+'">'+cmdHTML(m,L)+'</div></div>'+
 '<figcaption><b>'+esc(pick(UI.showcase,L))+'</b> <span class="spx-badge spx-sbadge">'+esc(pick(UI.comp,L))+'</span></figcaption></figure>'+
 '<figure class="spx-view"><div class="spx-stage"><canvas class="spx-dy" width="'+W+'" height="'+H+'" role="img" aria-label="'+esc(fill(pick(UI.dynAria,L),{n:nm}))+'"></canvas><div class="spx-cmdov '+corner+'">'+cmdHTML(m,L)+'</div></div>'+
 '<figcaption><b>'+esc(pick(UI.dynamic,L))+'</b> <button type="button" class="spx-pp"></button> <button type="button" class="spx-re">'+esc(pick(UI.again,L))+'</button> <label><input type="checkbox" class="spx-sl"> '+esc(pick(UI.slow,L))+'</label> <label><input type="checkbox" class="spx-gh" checked> '+esc(pick(UI.ghost,L))+'</label> <span class="spx-badge spx-tbadge" hidden></span></figcaption></figure></div>'+
 '<p class="spx-desc"><span class="spx-cmdline">'+esc(pick(UI.cmd,L))+': '+cmdHTML(m,L)+'</span> '+esc(pick(m.desc,L))+'</p>'+
 '<details class="spx-pr"><summary>'+esc(pick(UI.prompt,L))+'</summary><p>'+esc(pick(UI.save,L))+': <code>'+esc(m.showcase)+'</code><br>'+esc(pick(UI.refs,L))+': '+m.refs.map(function(r){return '<a href="'+esc(o.base+r)+'" download>'+esc(r.split("/").pop())+'</a>'}).join(" · ")+'</p><pre>'+esc(m.prompt_showcase)+'</pre><button type="button" class="spx-cp" data-k="prompt_showcase">'+esc(pick(UI.copy,L))+'</button></details>'+
 (m.prompt_sheet?'<details class="spx-pr"><summary>'+esc(pick(UI.sprompt,L))+'</summary><p>'+esc(pick(UI.save,L))+': <code>images/_sheets/motion/'+esc(m.id)+'_'+(m.who==="fruitfly"?"fly":"robo")+'.png</code></p><pre>'+esc(m.prompt_sheet)+'</pre><button type="button" class="spx-cp" data-k="prompt_sheet">'+esc(pick(UI.copy,L))+'</button></details>':"");
 var st=el.querySelector(".spx-st"),sx=st.getContext("2d"),dy=el.querySelector(".spx-dy"),dx=dy.getContext("2d");
 var mv=new Move(m,o);mv.reset();
 var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
 var C={mv:mv,ctx:dx,opt:{slow:false,ghost:true},playing:!reduce,visible:!IO};dy.__spx=C;if(IO)IO.observe(dy);ACTIVE.push(C);
 var pp=el.querySelector(".spx-pp");function lbl(){pp.textContent=C.playing?pick(UI.pause,L):pick(UI.play,L)}lbl();
 pp.onclick=function(){C.playing=!C.playing;lbl();ensureLoop()};
 el.querySelector(".spx-re").onclick=function(){mv.reset();C.playing=true;lbl();ensureLoop()};
 el.querySelector(".spx-sl").onchange=function(e){C.opt.slow=e.target.checked};
 el.querySelector(".spx-gh").onchange=function(e){C.opt.ghost=e.target.checked};
 [].forEach.call(el.querySelectorAll(".spx-cp"),function(b){b.onclick=function(){var s=m[b.getAttribute("data-k")];function ok(){b.textContent=pick(UI.copied,L);setTimeout(function(){b.textContent=pick(UI.copy,L)},1400)}
  if(navigator.clipboard)navigator.clipboard.writeText(s).then(ok,function(){});else{var ta=document.createElement("textarea");ta.value=s;document.body.appendChild(ta);ta.select();try{document.execCommand("copy");ok()}catch(e){}ta.remove()}}});
 mv.onready=function(){mv.drawStatic(sx);if(!C.playing){mv.t=(m.hit-.5)*115;mv.step(0,C.opt);mv.drawDyn(dx,C.opt)}
  if(mv.temp){var tb=el.querySelector(".spx-tbadge");tb.hidden=false;tb.textContent=fill(pick(UI.temp,L),{s:m.stand_in.sheet,id:m.id})}};
 mv.drawStatic(sx);
 // Genspark 그림이 있으면 바꿔 끼운다
 var im=new Image();im.onload=function(){var img=document.createElement("img");img.src=im.src;img.alt=fill(pick(UI.showAria,L),{n:nm});img.className="spx-img";st.replaceWith(img);
  var b=el.querySelector(".spx-sbadge");b.textContent=pick(UI.gen,L);b.classList.add("spx-ok")};im.src=o.base+m.showcase;
 return el}

function css(){if(document.getElementById("spx-css"))return;var s=document.createElement("style");s.id="spx-css";s.textContent=
 ".spx{--ink:#1d1a22}.spx-chips{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0 14px}.spx-chips button{border:2px solid var(--ink);background:#fff;font:inherit;font-size:14px;padding:5px 12px;border-radius:999px;cursor:pointer;box-shadow:2px 2px 0 var(--ink)}.spx-chips button[aria-pressed=true]{background:var(--ink);color:#fff}"+
 ".spx-list{display:flex;flex-direction:column;gap:18px}.spx-card{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:12px 14px;box-shadow:4px 4px 0 var(--ink);min-width:0}"+
 ".spx-hd{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-bottom:8px}.spx-hd h3{margin:0;font-size:18px}.spx-id{font-family:ui-monospace,monospace;font-size:12px;background:var(--spx);color:#fff;padding:2px 8px;border-radius:6px;border:2px solid var(--ink)}.spx-who{color:#6b6470;font-size:14px}"+
 ".spx-views{display:grid;grid-template-columns:1fr 1fr;gap:12px}.spx-view{margin:0;min-width:0}.spx-stage{position:relative;border:2px solid var(--ink);border-radius:10px;overflow:hidden;background:#efe4cf;aspect-ratio:16/9}.spx-stage canvas,.spx-stage img.spx-img{display:block;width:100%;height:100%;object-fit:cover}"+
 ".spx-cmdov{position:absolute;top:6%;display:flex;align-items:center;gap:2px;pointer-events:none;font-weight:800;color:#8a1f2a;font-size:clamp(14px,3vw,30px);line-height:1}.spx-tl{left:4%}.spx-tr{right:4%}"+
 ".spx-arw{display:inline-flex;flex-direction:column;align-items:center;text-shadow:2px 2px 0 #fff8e6}.spx-arw small{font-size:.38em;font-weight:700;letter-spacing:.02em}.spx-holdk{border-bottom:3px dashed #8a1f2a}.spx-plus{margin:0 .18em;font-size:.7em}"+
 ".spx-btn{display:inline-block;font-size:.55em;padding:.25em .55em;border-radius:999px;border:2px solid var(--ink);color:#fff;background:#8a1f2a;box-shadow:2px 2px 0 var(--ink)}.spx-btn.spx-k{background:#2f5fb0}.spx-mash{font-size:.5em;margin-left:.3em;animation:spxp .45s infinite alternate}@keyframes spxp{to{transform:scale(1.15)}}"+
 ".spx-view figcaption{display:flex;gap:8px;flex-wrap:wrap;align-items:center;font-size:13px;margin-top:6px}.spx-view figcaption button{border:2px solid var(--ink);background:#fff;font:inherit;font-size:12px;padding:2px 9px;border-radius:7px;cursor:pointer}"+
 ".spx-badge{font-size:11px;padding:1px 7px;border-radius:5px;border:1px solid #d9822b;color:#b0611a}.spx-badge.spx-ok{border-color:#2f9a64;color:#24774d}"+
 ".spx-desc{margin:10px 0 6px;font-size:14px}.spx-cmdline{display:none}.spx-pr{font-size:13px;margin-top:4px}.spx-pr pre{white-space:pre-wrap;word-break:break-word;background:#f6f4f0;border:1px solid #e2ded8;padding:8px;border-radius:6px;font-size:11px}.spx-cp{border:2px solid var(--ink);background:#fff;border-radius:7px;padding:2px 10px;cursor:pointer;font:inherit;font-size:12px}"+
 "@media (max-width:760px){.spx-views{grid-template-columns:1fr}}";document.head.appendChild(s)}

function mount(root,opt){opt=opt||{};var o={base:opt.base||"",lang:opt.lang||(document.documentElement.lang||"ko").slice(0,2),who:opt.who||"all",chips:opt.chips!==false};
 if(D.langs.indexOf(o.lang)<0)o.lang="en";css();root.classList.add("spx");root.innerHTML="";
 if(opt.heading!==false){var h=document.createElement("h2");h.textContent=pick(UI.title,o.lang);root.appendChild(h);var p=document.createElement("p");p.className="spx-lede";p.textContent=pick(UI.lede,o.lang);root.appendChild(p)}
 var chips=document.createElement("div");chips.className="spx-chips";var list=document.createElement("div");list.className="spx-list";
 if(o.chips){root.appendChild(chips)}root.appendChild(list);
 function render(){ACTIVE=ACTIVE.filter(function(c){return document.body.contains(c.ctx.canvas)&&!list.contains(c.ctx.canvas)});list.innerHTML="";
  D.moves.filter(function(m){return o.who==="all"||m.who===o.who}).forEach(function(m){list.appendChild(card(m,o))});ensureLoop()}
 function drawChips(){chips.innerHTML="";["all"].concat(D.order).forEach(function(k){var b=document.createElement("button");b.type="button";b.textContent=k==="all"?pick(UI.all,o.lang):pick(D.chars[k].name,o.lang);b.setAttribute("aria-pressed",String(k===o.who));b.onclick=function(){o.who=k;drawChips();render()};chips.appendChild(b)})}
 if(o.chips)drawChips();render();
 return {show:function(who){o.who=who;if(o.chips)drawChips();render()}}}
window.SPX={mount:mount,data:D,ui:UI,pick:pick};
})();
