// A continuous bed, two passing cars, overlapping kitchen sounds and a club behind masonry.
import {execFileSync} from 'node:child_process';
import {readFileSync, mkdirSync,renameSync} from 'node:fs';
import {strict as assert} from 'node:assert';
import {createHash} from 'node:crypto';
const cut=JSON.parse(readFileSync('contracts/cut.json'));
const sources=JSON.parse(readFileSync('sound/sources.json'));
const seconds=cut.frames/cut.fps;
const stage='.scratch/T06';
mkdirSync(stage,{recursive:true});
for(const [i,s] of sources.entries()){
  assert.equal(s.stem,cut.stem_order[i]);
  assert.equal(createHash('sha256').update(readFileSync(s.file)).digest('hex'),s.sha256);
}
// Evaluate at 10 ms intervals and start the next environment just before the eyes arrive.
function envelope(channel,fn=x=>x) {
  const values=cut.shots.map(s=>fn(s.mix[channel],s));
  const terms=[values[0]];
  for(let i=1;i<values.length;i++){
    const d=values[i]-values[i-1];
    const boundary=(cut.shots[i].start-1)/cut.fps;
    const width=channel===4 ? 3.35 : channel===2 ? 1.45 : 2.15;
    terms.push('('+d.toFixed(6)+')*(0.5-0.5*cos(PI*clip((t-'+(boundary-width/2+.05)+')/'+width+',0,1)))');
  }
  return "asetnsamples=n=480:p=0,volume='"+terms.join('+')+"':eval=frame";
}
const zero='asetpts=N/SR/TB';
const prep='aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,'+zero;
const graph=[
  '[0:a]'+prep+',asplit=2[r1][r2]',
  '[r1]lowpass=f=1670,'+envelope(0,x=>1.47-.5*x)+'[roof]',
  '[r2]'+envelope(0,x=>1.69*x*x)+'[rain]',
  '[1:a]'+prep+',highpass=f=157,asplit=2[c1][c2]',
  '[c1]lowpass=f=1420,'+envelope(1,x=>.19+.23*x)+'[murmur]',
  '[c2]lowpass=f=4950,'+envelope(1,x=>.61*x*x)+'[voices]',
  '[2:a]'+prep+',highpass=f=225,lowpass=f=10600,asplit=4[w1][w2][w3][w4]',
  '[w1][w2]acrossfade=d=1.8:c1=qsin:c2=qsin[w12]',
  '[w3][w4]acrossfade=d=1.8:c1=qsin:c2=qsin[w34]',
  '[w12][w34]acrossfade=d=1.8:c1=qsin:c2=qsin,atrim=duration='+seconds+','+
    'pan=stereo|c0=0.90*c0+0.1*c1|c1=0.83*c1+0.05*c0,'+envelope(2,x=>.67*x**1.12)+'[sizzle]',
  // Move a genuine pass-by from the long street tape to the first shot, then recede.
  '[3:a]aresample=48000,asplit=3[street][take1][take2]',
  '[street]pan=stereo|c0=c0|c1=0.89*c0,lowpass=f=1260,'+envelope(3,x=>.19+1.75*x)+'[far]',
  '[take1]atrim=start=28.5:duration=10,'+zero+',afade=t=in:d=1.7,afade=t=out:st=6:d=4,'+
    "aeval=val(0)*(1.54-0.109*t)|val(0)*(.36+.14*t):c=stereo[lefttoright]",
  '[take2]atrim=start=57:duration=15,'+zero+',afade=t=in:d=3,afade=t=out:st=10:d=5,'+
    "aeval=val(0)*(.12+.054*t)|val(0)*(.85-.04*t):c=stereo,adelay=75000:all=1[return]",
  '[4:a]atrim=start=18.55:duration='+seconds+','+prep+',highpass=f=36,lowpass=f=472,asplit=2[bass][door]',
  '[bass]lowpass=f=176,aecho=0.83:0.91:47|102:0.21|0.095,'+envelope(4,x=>.024+.38*x**1.15)+'[wall]',
  '[door]lowpass=f=384,'+envelope(4,x=>.145*x**2.8)+'[bleed]',
  '[roof][rain][murmur][voices][sizzle][far][lefttoright][return][wall][bleed]'+
    'amix=inputs=10:duration=longest:normalize=0,atrim=end_sample='+(seconds*48000)+','+
    'afade=t=in:d=0.65,afade=t=out:st='+(seconds-2.6)+':d=2.6,volume=1.22,'+
    'alimiter=limit=0.79:attack=6:release=125:latency=1:level=false[master]'
];
const temp=stage+'/balanced.flac';
execFileSync('ffmpeg',['-nostdin','-y','-v','error','-xerror',...sources.flatMap(s=>['-i',s.file]),
  '-filter_complex',graph.join(';'),'-map','[master]','-ar','48000','-ac','2','-sample_fmt','s16','-c:a','flac',
  '-metadata','title=Mercury Lane / Night market perspective',temp],
  {stdio:'inherit',timeout:120000,windowsHide:true});
renameSync(temp,cut.master);
console.log('Stereo master',cut.master,seconds,'s');
