(function(){var $=function(i){return document.getElementById(i)};
// Gym Timer
var L=[60,90,30],k=0,left=60,end=0,tick=null,fmt=function(s){return Math.floor(s/60)+':'+('0'+s%60).slice(-2)};
function draw(){$('tt').textContent=fmt(Math.ceil(left));$('ring').style.strokeDashoffset=477.5*(1-left/L[k])}
function stop(){clearInterval(tick);tick=null;$('tg').textContent=left>0&&left<L[k]?'Go on':'Start'}
$('tg').addEventListener('click',function(){if(tick)return stop();if(left<=0)left=L[k];end=Date.now()+left*1000;$('tg').textContent='Pause';tick=setInterval(function(){left=Math.max(0,(end-Date.now())/1000);draw();if(!left){stop();$('tt').textContent='Go!'}},100)});
$('tl').addEventListener('click',function(){stop();k=(k+1)%3;left=L[k];$('tl').textContent=L[(k+1)%3]+' s';$('tg').textContent='Start';draw()});
// Water
var ml=0;function sip(){$('wl').style.height=Math.min(100,ml/20)+'%';$('wt').textContent=ml<1000?ml+' ml':(ml/1000).toFixed(2).replace(/0$/,'')+' L'}
$('wf').addEventListener('click',function(){ml=Math.min(3000,ml+250);sip()});$('wr').addEventListener('click',function(){ml=0;sip()});sip();
// Push-ups
var n=0;function up(){$('pt').textContent=n;$('ps').textContent=n<10?'of 10':'Day 1 done'}$('pf').addEventListener('click',function(){n++;up()});$('pr').addEventListener('click',function(){n=0;up()});
// Rain, made in the browser. It only ever starts when someone taps it.
var ac=null,g=null,on=false,soft=false;function vol(v){g.gain.cancelScheduledValues(ac.currentTime);g.gain.linearRampToValueAtTime(v,ac.currentTime+.5)}
$('rf').addEventListener('click',function(){if(!ac){var X=window.AudioContext||window.webkitAudioContext;if(!X)return;ac=new X();var b=ac.createBuffer(1,ac.sampleRate*4,ac.sampleRate),d=b.getChannelData(0),l=0;for(var i=0;i<d.length;i++){l=.97*l+.03*(Math.random()*2-1);d[i]=l*5+(Math.random()*2-1)*.09}var s=ac.createBufferSource();s.buffer=b;s.loop=true;var f=ac.createBiquadFilter();f.type='highpass';f.frequency.value=260;g=ac.createGain();g.gain.value=0;s.connect(f);f.connect(g);g.connect(ac.destination);s.start()}
ac.resume();on=!on;vol(on?(soft?.1:.28):0);$('rf').classList.toggle('on',on);$('rf').setAttribute('aria-pressed',on);$('rt').textContent=on?'Stop':'Play rain'});
$('rv').addEventListener('click',function(){soft=!soft;$('rv').textContent=soft?'Louder':'Softer';if(on)vol(soft?.1:.28)});
document.addEventListener('visibilitychange',function(){if(document.hidden&&on)$('rf').click()});
// Shelf
var F=document.querySelectorAll('[data-f]');F.forEach(function(b){b.addEventListener('click',function(){F.forEach(function(z){z.setAttribute('aria-pressed',z===b)});document.querySelectorAll('.shelf li').forEach(function(l){l.hidden=!!b.dataset.f&&l.dataset.k!==b.dataset.f})})});
})();
