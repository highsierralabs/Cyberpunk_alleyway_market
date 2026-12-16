import {execFileSync} from 'node:child_process';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {existsSync} from 'node:fs';
export const root=fileURLToPath(new URL('../',import.meta.url));
export const exe=join(process.env.ProgramFiles,'Blender Foundation','Blender 5.2','blender.exe');
export function blender(args, opts={}){
  if(!existsSync(exe)) throw new Error('Blender 5.2 installation missing');
  execFileSync(exe,['-b','--factory-startup',...args],{cwd:root,stdio:'inherit',windowsHide:true,timeout:540000,...opts});
}
export function build(args){
  if(args[0]==='preview' && !existsSync(join(root,'contracts/cut.json'))) throw new Error('Missing shot contract');
  blender(['--python-exit-code','1','-P','kit/driver.py','--',...args]);
}
if(import.meta.main)build(process.argv.slice(2));
