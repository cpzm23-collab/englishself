const CH={pong:{n:"퐁이",d:"겁 많은 아기 오리"},dal:{n:"달수",d:"장난꾸러기 수달"},do:{n:"도치",d:"똑똑한 고슴도치"}};
const CHK=["pong","dal","do"];
const mascot=(mood="happy",w=96,who)=>{who=who||CHK[Math.floor(Math.random()*3)];const L="#5a463e",lw=2.6,C="#ffb3bd";
 const st=`stroke="${L}" stroke-width="${lw}" stroke-linejoin="round" stroke-linecap="round"`;
 const P={pong:{b:"#ffe27a",f:"#ffb878"},dal:{b:"#d7b08a",f:"#b48a66",m:"#fcefe0"},do:{b:"#fff2e2",f:"#a8866e",s:"#b8957c"}}[who];
 const E1=59,E2=81,EY=80;let back="",body="";
 const feet=`<ellipse cx="57" cy="126" rx="9" ry="4.5" fill="${P.f}" ${st}/><ellipse cx="83" cy="126" rx="9" ry="4.5" fill="${P.f}" ${st}/>`;
 const blob=(c)=>`<path d="M70 38c30 0 50 18 50 46c0 26-20 40-50 40s-50-14-50-40c0-28 20-46 50-46z" fill="${c}" ${st}/>`;
 if(who==="pong"){body=`<path d="M66 39q-4-9 1-12M70 38q1-10 7-11M74 39q6-6 11-3" fill="none" ${st}/>`+feet+blob(P.b)}
 else if(who==="dal"){back=`<path d="M112 108q20 2 19-16q-1-8-7-5q1 10-13 12z" fill="${P.b}" ${st}/>`;
  body=`<circle cx="36" cy="52" r="8" fill="${P.b}" ${st}/><circle cx="104" cy="52" r="8" fill="${P.b}" ${st}/>`+feet+blob(P.b)+`<ellipse cx="70" cy="92" rx="27" ry="20" fill="${P.m}"/>`}
 else{let s="M18 92";const n=11;for(let i=0;i<=n;i++){const a=Math.PI*(1.02+i/n*0.96),r=i%1?0:62,x=70+Math.cos(a)*68,y=88+Math.sin(a)*62,ax=70+Math.cos(a-0.14)*50,ay=88+Math.sin(a-0.14)*46;s+=` Q${ax.toFixed(1)} ${ay.toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}`}
  back=`<path d="${s} Z" fill="${P.s}" ${st}/>`;body=`<circle cx="40" cy="54" r="7" fill="${P.b}" ${st}/><circle cx="100" cy="54" r="7" fill="${P.b}" ${st}/>`+feet+blob(P.b)}
 const af=who==="pong"?"#ffd45c":P.b;
 const arm=(x,y,r=0)=>`<ellipse cx="${x}" cy="${y}" rx="7.5" ry="5.5" fill="${af}" ${st} transform="rotate(${r} ${x} ${y})"/>`;
 const arms={happy:arm(24,98,20)+arm(116,98,-20),cheer:arm(22,58,-50)+arm(118,58,50),think:arm(24,98,20)+arm(84,106,-30)};
 arms.wow=arms.cheer;arms.sad=arm(28,104,40)+arm(112,104,-40);arms.sleep=arms.happy;
 const eye=x=>`<ellipse cx="${x}" cy="${EY}" rx="4.6" ry="5.6" fill="${L}"/><circle cx="${x+1.6}" cy="${EY-2.2}" r="1.8" fill="#fff"/>`;
 const blush=`<ellipse cx="${E1-13}" cy="${EY+9}" rx="7.5" ry="4.5" fill="${C}" opacity=".85"/><ellipse cx="${E2+13}" cy="${EY+9}" rx="7.5" ry="4.5" fill="${C}" opacity=".85"/>`;
 const arc=(x,up)=>`<path d="M${x-5} ${EY}q5 ${up?-6:5} 10 0" fill="none" ${st}/>`;
 const starE=x=>`<path d="M${x} ${EY-6}l1.8 3.8 4.2.5-3.1 2.9.8 4.1-3.7-2.1-3.7 2.1.8-4.1-3.1-2.9 4.2-.5z" fill="#ffd34d" stroke="${L}" stroke-width="1.4" stroke-linejoin="round"/>`;
 const eyes={happy:eye(E1)+eye(E2),cheer:arc(E1,1)+arc(E2,1),wow:starE(E1)+starE(E2),sleep:arc(E1,0)+arc(E2,0)+`<text x="110" y="44" font-size="14" fill="${L}" font-family="Jua,sans-serif">z</text><text x="120" y="32" font-size="10" fill="${L}" font-family="Jua,sans-serif">z</text>`,
  think:eye(E1+2)+eye(E2+2)+`<path d="M${E1-4} ${EY-10}l8-2M${E2-2} ${EY-12}l8 2" fill="none" ${st}/>`,
  sad:`<path d="M${E1-6} ${EY-7}l9-3M${E2+6} ${EY-7}l-9-3" fill="none" ${st}/><circle cx="${E1}" cy="${EY+1}" r="3.4" fill="${L}"/><circle cx="${E2}" cy="${EY+1}" r="3.4" fill="${L}"/><path d="M${E1-7} ${EY+4}q-2.5 6 .5 7.5q3-2-.5-7.5z" fill="#9fd3ff" stroke="${L}" stroke-width="1.4"/>`};
 const MY=EY+12;let mouth;
 if(who==="pong"){const open=mood==="cheer"||mood==="wow";
  mouth=open?`<path d="M62 ${MY-3}q8-4 16 0q-1 4-8 4t-8-4z" fill="${P.f}" ${st}/><path d="M64 ${MY+1}q6 8 12 0q-6 2-12 0z" fill="#ff9f8a" ${st}/>`:
   mood==="sad"?`<path d="M63 ${MY}q7-4 14 0q-7 3-14 0z" fill="${P.f}" ${st}/>`:`<path d="M62 ${MY-1}q8-5 16 0q-8 5-16 0z" fill="${P.f}" ${st}/>`}
 else{const nose=who==="dal"?`<ellipse cx="70" cy="${MY-4}" rx="3.6" ry="2.6" fill="${L}"/><path d="M54 ${MY-1}h-8M54 ${MY+3}l-7 2M86 ${MY-1}h8M86 ${MY+3}l7 2" stroke="${L}" stroke-width="1.3" stroke-linecap="round"/>`:`<circle cx="70" cy="${MY-4}" r="2.8" fill="${L}"/>`;
  const m={happy:`<path d="M66 ${MY+1}q2 3 4 0q2 3 4 0" fill="none" ${st}/>`,cheer:`<path d="M65 ${MY}h10q0 8-5 8t-5-8z" fill="#ff9f8a" ${st}/>`,wow:`<ellipse cx="70" cy="${MY+3}" rx="3.5" ry="4" fill="#ff9f8a" ${st}/>`,
   think:`<path d="M67 ${MY+3}h6" fill="none" ${st}/>`,sad:`<path d="M66 ${MY+5}q4-4 8 0" fill="none" ${st}/>`,sleep:`<ellipse cx="70" cy="${MY+3}" rx="2.4" ry="1.8" fill="${L}"/>`}[mood]||"";
  mouth=nose+m}
 const extra=mood==="think"?`<text x="114" y="46" font-size="20" fill="#6f8cff" font-family="Jua,sans-serif">?</text>`:mood==="wow"?`<path d="M118 34l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" fill="#ffd34d" stroke="${L}" stroke-width="1.2"/>`:"";
 return `<svg viewBox="0 0 140 140" width="${w}" height="${w}" aria-hidden="true" class="pungi">${back}${body}${arms[mood]||arms.happy}${blush}${eyes[mood]||eyes.happy}${mouth}${extra}</svg>`};
