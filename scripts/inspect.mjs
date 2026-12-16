import {existsSync,readFileSync as read,statSync,mkdirSync,writeFileSync} from 'node:fs';
import {join,basename,dirname,resolve} from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {blender} from './build.mjs';
import {audio} from './task.mjs';
const [mode,folder='delivery']=process.argv.slice(2);
const spec=JSON.parse(read('contracts/cut.json'));
const cases=[],env={node:process.version,platform:process.platform};
const file=p=>join(folder,basename(p));
const film=file(spec.movie),scene=file(spec.scene);
const check=(id,ok,details)=>{ console.log(ok?'PASS':'FAIL',id,details??''); cases.push({id,outcome:ok?'pass':'fail'}); };
const sha=p=>createHash('sha256').update(read(p)).digest('hex');
const run=(exe,args)=>execFileSync(exe,args,{timeout:210000,windowsHide:true,maxBuffer:150*1024*1024});
const ff=(...args)=>run('ffmpeg',['-nostdin','-v','error','-xerror',...args]);
const report=process.env.GCG_RESULT;
const failMissing=ids=>{
  for(const id of ids)cases.push({id,outcome:'skip',qualifications:['Required delivery input unavailable for '+mode]});
};
if(mode==='scene'){
  if(!existsSync(scene))failMissing(['reopen','actions','cameras']);
  else {
    mkdirSync('.scratch/check',{recursive:true});
    const p=resolve('.scratch/check/scene-'+process.pid+'.json');
    blender(['--disable-autoexec',resolve(scene),'--python-exit-code','1','-P','tests/scene.py','--',p]);
    for(const [id,ok] of Object.entries(JSON.parse(read(p))))check(id,ok);
  }
}else if(mode==='film'){
  if(!existsSync(film))failMissing(['motion','timing','dissolves','stereo']);
  else {
    const streams=JSON.parse(run('ffprobe',['-v','error','-show_streams','-of','json',film])).streams;
    const v=streams.find(s=>s.codec_type==='video'), a=streams.find(s=>s.codec_type==='audio');
    const frames=ff('-i',film,'-an','-vf','scale=160:90:flags=area,format=gray','-fps_mode','passthrough','-f','rawvideo','-');
    const size=160*90;
    function delta(f,g){
      if((Math.max(f,g)+1)*size>frames.length)return 0;
      let total=0;
      for(let j=0;j<size;j++)total+=Math.abs(frames[f*size+j]-frames[g*size+j]);
      return total/size;
    }
    // An endpoint pair can miss a long freeze entirely inside a shot.
    const moves=spec.shots.map(s=>Math.min(...Array.from({length:6},(_,i)=>{
      const f=s.start-1+24*(i+1);
      return delta(f,f+24);
    })));
    check('timing',v?.codec_name==='h264'&&v.width===spec.width&&v.height===spec.height&&v.r_frame_rate==='24/1'&&
      frames.length===spec.frames*size&&moves.every(x=>x>1.2),[frames.length/size,...moves.map(x=>x.toFixed(2))]);
    const live=[1930,1987,2040,2104].map(t=>delta(t,t+41));
    check('motion',live.every(v=>v>.055),live.map(n=>n.toFixed(3)));
    // Reject an abrupt edit: over each one-second join change must be distributed,
    // allowing motion within the plates. Inspect matching strips in addition.
    const ratios=spec.shots.slice(1).map(s=>{
      const steps=Array.from({length:23},(_,j)=>delta(s.start-13+j,s.start-12+j));
      return Math.max(...steps)/Math.max(.001,steps.reduce((x,y)=>x+y,0));
    });
    // Compare the decoded midpoint with both independently rendered plates. A
    // smoothly moving shot on its own can pass the temporal-spread test above.
    const refs=JSON.parse(read('tests/joins.json'));
    const residual=refs.map(({frame,outgoing,incoming},i)=>{
      const a=Buffer.from(outgoing,'base64'),b=Buffer.from(incoming,'base64');
      if(frame!==spec.shots[i+1]?.start||a.length!==576||b.length!==576)return Infinity;
      let mismatch=0,contrast=0;
      for(let j=0;j<576;j++){
        const base=(frame-1)*size+Math.floor(j/32)*800+(j%32)*5;
        let sum=0;
        for(let y=0;y<5;y++)for(let x=0;x<5;x++)sum+=frames[base+y*160+x];
        mismatch+=Math.abs(sum/25-(a[j]+b[j])/2);
        contrast+=Math.abs(a[j]-b[j]);
      }
      return contrast>576*8?mismatch/contrast:Infinity;
    });
    console.log('midpoint residual / camera difference',residual.map(x=>x.toFixed(3)));
    check('dissolves',ratios.every(x=>x>.001&&x<.32)&&residual.length===ratios.length&&
      residual.every(x=>x<.23),ratios.map(x=>x.toFixed(3)));
    let good=a?.codec_name==='aac'&&a.channels===2&&+a.sample_rate===48000&&Math.abs(+a.duration-90)<.05;
    if(good){
      const pcm=f=>ff('-i',f,'-map','0:a:0','-ar','12000','-ac','2','-f','s16le','-');
      const master=pcm(spec.master), mix=pcm(film);
      let energy=0,err=0;
      good=good&&master.length===90*48000&&mix.length>=master.length-1024;
      for(let i=0;i<Math.min(master.length,mix.length);i+=2){
        const x=master.readInt16LE(i),y=mix.readInt16LE(i);
        energy+=x*x;err+=(x-y)**2;
      }
      for(let sec=0;sec<90;sec++){
        let peak=0;
        for(let k=sec*48000;k<Math.min(mix.length,(sec+1)*48000);k+=2)peak=Math.max(peak,Math.abs(mix.readInt16LE(k)));
        if(peak<20)good=false;
      }
      console.log('relative decoded audio error energy',err/energy);
      good=good&&energy>0&&err/energy<.10;
    }
    check('stereo',good);
  }
}else if(mode==='package'){
  const req=['README.md','docs/BUILD.md','THIRD_PARTY.md',film,scene,join(folder,'index.json')];
  if(!req.every(existsSync))failMissing(['bundle']);
  else{
    const hashes=JSON.parse(read(join(folder,'index.json')));
    const bad=[];
    for (const p of [spec.movie,spec.scene,spec.master])
      if(hashes[p]!==sha(p)||statSync(p).size>=100*1024*1024)bad.push(p);
    for(const doc of req.slice(0,3))for(const m of read(doc,'utf8').matchAll(/\]\(([^)]+)\)/g)){
      const name=m[1].split('#')[0];
      if(name&&!name.includes('://')&&!existsSync(resolve(dirname(doc),decodeURIComponent(name))))bad.push(name);
    }
    audio();
    check('bundle',!bad.length,bad);
  }
}else throw Error('Unknown release check');
if(report)writeFileSync(report,JSON.stringify({schema:'gcg-result/1',environment:env,cases}));
if(cases.some(c=>c.outcome==='fail'||(c.outcome==='skip'&&!(report&&process.env.GCG_RUN_ID))))process.exitCode=1;
