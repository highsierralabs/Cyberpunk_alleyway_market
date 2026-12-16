// Overlap two moving cameras at each boundary and lay one continuous stereo stem.
// The shot queue and color transform extend the authorized apartment edit.
import {execFileSync} from 'node:child_process';
import {readFileSync as read,renameSync,statSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {basename,join} from 'node:path';
import {strict as assert} from 'node:assert';

const root='.scratch/T07';
const cut=JSON.parse(read('contracts/cut.json'));
const {fps,shots,step,frames,hold,dissolve,handles,width,height}=cut;
assert(fps===24 && shots.length===10 && step===192 && hold===240 && dissolve===2*handles);
const test=process.argv.includes('--timing');
const tmp=join(root,(test?'timing':'finish')+'.mp4');
const scene=join(root,basename(cut.scene));
const key=createHash('sha256').update(read(scene)).update(read('production/render.py'))
  .update(read('contracts/cut.json')).digest('hex').slice(0,16);
if(!test)assert.equal(read(join(root,'queue.txt'),'utf8').trim(),key,'render queue is stale');
const inputs=[],filters=[];
const two=x=>String(x).padStart(2,'0');
for (const [i,shot] of shots.entries()){
  const {render_start:start,render_end:end}=shot;
  const dir=join(root,key,'cam'+two(shot.id));
  if(test){
    inputs.push('-framerate',String(fps),'-loop','1','-threads','1','-i',join(root,'study','c'+two(shot.id)+'-1.jpg'));
  }else{
    for(let f=start;f<=end;f++){
      const path=join(dir,'f'+String(f).padStart(4,'0')+'.jpg');
      assert(statSync(path).size>1000,'incomplete frame '+path);
    }
    inputs.push('-framerate',String(fps),'-start_number',String(start),'-threads','2','-i',join(dir,'f%04d.jpg'));
  }
  const size=test?'480:270':width+':'+height;
  filters.push('['+i+':v]trim=end_frame='+(end-start+1)+',settb=1/'+fps+',setpts=N,scale='+size+
    ':in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv444p,setsar=1[v'+i+']');
  if (i) filters.push('['+(i===1?'v0':'m'+(i-1))+'][v'+i+']xfade=transition=fade:duration='+
    (dissolve/fps)+':offset='+((start-1)/fps)+'[m'+i+']');
}
// Temporal chroma cleanup leaves thin rain streaks visible against the dark shopfronts.
filters.push('[m9]hqdn3d=0.6:0.45:2.6:2.0,format=yuv420p[out]');
execFileSync('ffmpeg',['-y','-nostdin','-xerror','-v','error',...inputs,'-i',cut.master,
  '-filter_complex_threads','6','-filter_complex',filters.join(';'),'-map','[out]','-map','10:a:0',
  '-frames:v',String(frames),'-r',String(fps),'-c:v','libx264','-preset',test?'veryfast':'medium','-threads','10',
  '-crf',test?'21':'16','-maxrate','7800k','-bufsize','12000k','-colorspace','bt709',
  '-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000',
  '-metadata','title=Mercury Lane','-movflags','+faststart',tmp],
  {stdio:'inherit',timeout:1200000,windowsHide:true});
const {streams}=JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-of','json',tmp]));
assert(+streams[0].nb_frames===frames && Math.abs(+streams[1].duration-frames/fps)<.04);
console.log(test?'Timing study':'Master',frames,'frames and stereo',statSync(tmp).size,'bytes');
if(!test)renameSync(tmp,join(root,basename(cut.movie)));
