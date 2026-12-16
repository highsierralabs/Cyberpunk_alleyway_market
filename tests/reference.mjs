// Derive independent low-resolution luma references from the two real camera plates.
// Run only after accepting a new camera edit, never from an inspection of the MP4.
import {readFileSync,writeFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {join} from 'node:path';
import assert from 'node:assert/strict';
const base='.scratch/T07';
const id=readFileSync(join(base,'queue.txt'),'utf8').trim();
assert.match(id,/^[a-f0-9]{16}$/);
const cut=JSON.parse(readFileSync('contracts/cut.json'));
function plate(i,f){
  const path=join(base,id,'cam'+String(i).padStart(2,'0'),'f'+String(f).padStart(4,'0')+'.jpg');
  const raw=execFileSync('ffmpeg',['-nostdin','-v','error','-xerror','-i',path,
    '-vf','scale=32:18:flags=area:in_range=full:out_range=full,format=gray','-frames:v','1','-f','rawvideo','-']);
  assert.equal(raw.length,32*18);
  return raw.toString('base64');
}
const refs=cut.shots.slice(1).map(({id,start})=>({
  frame:start, outgoing:plate(id-1,start),incoming:plate(id,start)
}));
writeFileSync('tests/joins.json',JSON.stringify(refs,null,2)+'\n');
