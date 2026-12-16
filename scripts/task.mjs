import {build} from './build.mjs';
import {readFileSync as read, existsSync, statSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {join} from 'node:path';
import {readPlans, findPlan} from './plans-check.mjs';
const cut=JSON.parse(read('contracts/cut.json'));
export const checkCut=()=>{
  const c=cut;
  assert(c.shots.length===10 && c.step===192 && c.frames===2160 && c.hold===240 && c.fps===24);
  assert(c.dissolve===24 && c.handles===12);
  assert.equal(c.shots.reduce((n,x)=>n+x.render_end-x.render_start+1,0),2376);
  for(const [i,x] of c.shots.entries()){
    assert.equal(x.start,1+192*i);
    assert.equal(x.end,x.start+191);
    assert.equal(x.render_start,x.start-(i?12:0));
    assert.equal(x.render_end,x.end+(i===9?240:12));
    assert.equal(x.mix.length,5);
  }
  const a=JSON.parse(read('contracts/block.json'));
  assert.equal(a.bays.length,14);
  assert.equal(new Set(a.bays.map(b=>b.side+':'+b.y)).size,14);
  for(const [p,d] of Object.entries(JSON.parse(read('toolchain.lock.json')).sha256))
    assert.equal(createHash('sha256').update(read(p)).digest('hex'),d,p);
};
export function audio(){
  const src=JSON.parse(read('sound/sources.json'));
  assert.equal(src.length,5);
  for(const a of src){
    assert(a.url.startsWith('https://')&&a.author&&a.terms&&a.file.startsWith('sound/'));
    assert.equal(createHash('sha256').update(read(a.file)).digest('hex'),a.sha256,a.file);
  }
  const s=JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-of','json',cut.master])).streams[0];
  assert(s.channels===2 && +s.sample_rate===48000 && Math.abs(+s.duration-90)<.001);
  execFileSync('ffmpeg',['-nostdin','-v','error','-xerror','-i',cut.master,'-f','null','-'],{timeout:30000,windowsHide:true});
}
export const candidate=()=> {
  for(const f of [cut.scene,cut.movie]){
    const p=join('.scratch/T07',f.split('/').pop());
    assert(existsSync(p)&&statSync(p).size>10000,'Missing candidate '+p);
  }
  execFileSync(process.execPath,['scripts/inspect.mjs','scene','.scratch/T07'],{stdio:'inherit'});
  execFileSync(process.execPath,['scripts/inspect.mjs','film','.scratch/T07'],{stdio:'inherit'});
};
if(import.meta.main){
  const id=process.argv[2];
  assert(findPlan(readPlans(),id),'Unknown task '+id);
  checkCut();
  if(id==='T00')build(['fixture']);
  else if(id in cut.modules)build(['validate',id]);
  else if(id==='T06')audio();
  else if(['T07','T08'].includes(id))candidate();
  else if(id==='T09')execFileSync(process.execPath,['scripts/inspect.mjs','package'],{stdio:'inherit'});
  else throw Error('unregistered task');
  console.log('PASS',id);
}
