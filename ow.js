(function(){
// today's date in the orange bar, the way portals did it
var d=new Date(),dn=document.querySelector(".dt-d");
if(dn){try{dn.textContent=d.toLocaleDateString("en-US",{weekday:"long",month:"long",day:"numeric"})}catch(e){}}
// show finder: pick a show or a city, press GO!
var f=document.querySelector(".fd");
if(f)f.onsubmit=function(e){e.preventDefault();var v=f.show.value||f.city.value;if(v)location.href=v};
// footer menus jump to a section
document.querySelectorAll("select.jump").forEach(function(s){s.onchange=function(){if(s.value){if(/^https?:/.test(s.value))window.open(s.value,"_blank","noopener");else location.href=s.value}}});
// open the details of a show you land on
function openHash(){var t=location.hash&&document.getElementById(location.hash.slice(1));if(t){var dd=t.querySelector("details");if(dd)dd.open=true}}
openHash();addEventListener("hashchange",openHash);
// newsletter boxes: same Mailchimp list as the live site
function mc(v,tag,m,btn){var cb="mc"+Date.now(),s=document.createElement("script");btn.disabled=true;m.textContent="Sending\u2026";
window[cb]=function(r){delete window[cb];s.remove();btn.disabled=false;var t=(r.msg||"").replace(/<[^>]*>/g,"").replace(/^\d+ - /,"");
if(r.result=="success")m.textContent=/confirm/i.test(t)?"Almost there: check your inbox to confirm.":"You\u2019re on the list.";
else if(/already subscribed/i.test(t))m.textContent="You\u2019re already on the list.";else m.textContent=t||"Something went wrong, try again."};
s.onerror=function(){btn.disabled=false;m.textContent="Something went wrong, try again."};
s.src="https://meanwhilegettingmeaner.us5.list-manage.com/subscribe/post-json?u=4116d1b934ea9fedf41d66f30&id=f8bdebd941&f_id=0013e9e4f0&EMAIL="+encodeURIComponent(v)+(tag?"&tags="+tag:"")+"&b_4116d1b934ea9fedf41d66f30_f8bdebd941=&c="+cb;
document.body.appendChild(s)}
document.querySelectorAll("form.nl").forEach(function(n){n.onsubmit=function(e){e.preventDefault();var v=n.email.value.trim(),m=n.querySelector(".nl-msg");
if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)){m.textContent="That email doesn\u2019t look right.";n.email.focus();return}
mc(v,n.dataset.tag||"",m,n.querySelector("button"))}});
})();
// live cams: reload each still on its own clock, only while the page is in view
(function(){var cams=[].slice.call(document.querySelectorAll("img.live"));if(!cams.length)return;
function stamp(img){var t=img.closest(".cam").querySelector(".cam-t");if(t)t.textContent="updated "+new Date().toLocaleTimeString("en-US",{hour:"numeric",minute:"2-digit",second:"2-digit"})}
cams.forEach(function(img){var every=(+img.dataset.every||5)*1000;img.onload=function(){stamp(img)};
img.onerror=function(){var t=img.closest(".cam").querySelector(".cam-t");if(t)t.textContent="camera offline"};
setInterval(function(){if(document.hidden)return;var r=img.getBoundingClientRect();if(r.bottom<-200||r.top>innerHeight+200)return;
img.src=img.dataset.src+(img.dataset.src.indexOf("?")<0?"?":"&")+"t="+Date.now()},every)})})();
// "join the list" gifs: jump to the newsletter box and put the cursor in it
document.querySelectorAll("a[data-list]").forEach(function(a){a.onclick=function(e){var box=document.getElementById("newsletter");if(!box)return;e.preventDefault();box.scrollIntoView({behavior:"smooth",block:"center"});var i=box.querySelector("input");if(i)setTimeout(function(){i.focus({preventScroll:true})},450);box.classList.add("flash");setTimeout(function(){box.classList.remove("flash")},1600)}});
// gifs only fill space that's already there: a gif is shown only if it doesn't make the page longer
(function(){
  var cols=document.querySelector(".cols");if(!cols)return;
  var lc=cols.querySelector(".lc"),cc=cols.querySelector(".cc"),rc=cols.querySelector(".rc");
  var slots=[].slice.call(document.querySelectorAll(".lb-ad,.rb-ad,.c-ad"));
  function fit(){
    var phone=matchMedia("(max-width: 760px)").matches;
    slots.forEach(function(s){s.style.display="none"});
    if(phone){var c=document.querySelector(".c-ad");if(c)c.style.display="";return} // stacked: keep just the one small banner
    var base=cols.offsetHeight; // page length with no gifs at all
    slots.forEach(function(s){s.style.display="";if(cols.offsetHeight>base+1)s.style.display="none"});
  }
  fit();addEventListener("load",fit);addEventListener("resize",function(){clearTimeout(fit.t);fit.t=setTimeout(fit,200)});
  document.querySelectorAll("details").forEach(function(d){d.addEventListener("toggle",fit)});
})();
