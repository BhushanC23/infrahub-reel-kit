const fs=require('fs'),path=require('path'),{chromium}=require('playwright-core');
const [exe,folder,mode]=process.argv.slice(2),d=path.resolve(folder);
const fonts=['Poppins-Regular.ttf','Poppins-SemiBold.ttf','Poppins-Bold.ttf'];
const cfg=mode==='check'?{}:JSON.parse(fs.readFileSync(path.join(d,'timeline.json')));
const style=cfg.style||{};
const data=fonts.map(k=>fs.readFileSync('fonts/'+k).toString('base64'));
for(const k of style.extraFonts||[]){
 if(!/^[\w .-]+\.(ttf|otf)$/i.test(k))throw Error('Only font filenames in asset/');
 data.push(fs.readFileSync(path.join(process.env.INFRAHUB_ASSETS || 'asset',k)).toString('base64'));
}
(async()=>{
 const browser=await chromium.launch({executablePath:exe,headless:true,args:['--disable-background-networking']});
 try{
 const p=await browser.newPage();
 await p.route('**/*',r=>r.abort());
 await p.evaluate(async ({data,style,lang})=>{
  document.documentElement.lang=lang||'mr';
  await Promise.all(data.map(async (v,i)=>document.fonts.add(await new FontFace('F'+i,'url(data:font/ttf;base64,'+v+')').load())));
  const canvas=document.createElement('canvas');canvas.width=1080;canvas.height=340;
  const g=canvas.getContext('2d');g.textAlign='center';g.textBaseline='alphabetic';
  window.paint=({lines,faces,sizes,start,f,proof})=>{
   g.clearRect(0,0,1080,340);
   if(proof){g.fillStyle='#49434e';g.fillRect(0,0,1080,340)}
   for(let j=0;j<lines.length;j++){
    const words=lines[j].split(' '),accent=j===lines.length-1,face=faces[+accent];
    let sz=sizes[+accent];g.font=sz+'px F'+face;
    const full=lines[j],m=g.measureText(full);sz=Math.min(sz,sz*858/m.width);
    g.font=sz+'px F'+face;
    const box=g.measureText(full);
    const h=box.actualBoundingBoxAscent+box.actualBoundingBoxDescent;
    const center=lines.length===1?170:(j===0?148-h/2:164+h/2);
    const y=center+(box.actualBoundingBoxAscent-box.actualBoundingBoxDescent)/2;
    let x=540-box.width/2;
    for(let k=0;k<words.length;k++){
     const word=words[k],w=g.measureText(word).width;
     const age=f-start[j][k],a=Math.min(1,(age+1)/4);
     if(age>=0){
       g.save();g.translate(x+w/2,y+14*(1-a)**2);g.globalAlpha=1-(1-a)**2;
       const z=1-(accent?.09:.045)*(1-a)**2+(accent?.022:0)*Math.sin(Math.PI*a);
       g.scale(z,z);g.fillStyle=accent?(style.accent||'#ffec24'):(style.text||'#fffefd');
       g.shadowBlur=10;g.shadowColor='rgba(16,8,12,.94)';g.shadowOffsetY=4;
       g.fillText(word,0,0);g.shadowBlur=3;g.shadowOffsetY=1;g.shadowColor='rgba(0,0,0,.72)';
       g.fillText(word,0,0);g.restore()
     }
     x+=w+g.measureText(' ').width;
    }
   }
   return canvas.toDataURL().split(',')[1];
  };
 },{data,style,lang:cfg.language});
 const put=async(name,args)=>fs.writeFileSync(path.join(d,name+'.png'),Buffer.from(await p.evaluate(a=>window.paint(a),args),'base64'));
 if(mode==='check'){
   fs.mkdirSync(d,{recursive:true});
   await put('type',{lines:['अक्षर तपासणी','स्वागत'],faces:[0,1],sizes:[80,98],start:[[0,0],[0]],f:5,proof:true});
   return;
 }
 fs.mkdirSync(path.join(d,'strips'),{recursive:true});
 const ids=Array(cfg.frames).fill(''),made=new Set();
 for(const [i,[a,b,copy,times]] of cfg.captions.entries()){
   let count=0;
   const lines=copy.split('|'),start=lines.map(s=>s.split(' ').map(()=>times[count++]));
   if(count!==times.length||times[0]!==a||times.at(-1)>=b)throw Error('Cue '+i);
   for(let f=a;f<b;f++){
     const hash=i+'_'+times.map(t=>Math.max(0,Math.min(4,f-t+1))).join('');
     if(!made.has(hash)){await put('strips/'+hash,{lines,faces:cfg.faces,sizes:cfg.sizes,start,f});made.add(hash)}
     ids[f]=hash;
   }
 }
 fs.writeFileSync(path.join(d,'frames.json'),JSON.stringify(ids));console.log(made.size);
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
