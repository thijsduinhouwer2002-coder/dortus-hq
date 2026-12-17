"""python voorcontrole.py UITMAP clip.mp4 [clip2.mp4 ...] (FFmpeg en ffprobe)."""
from pathlib import Path
from subprocess import run, CalledProcessError
import sys, json, re, hashlib

def check(path, out):
    probe = run(['ffprobe','-v','error','-show_streams','-of','json',str(path)],
                capture_output=True,check=True)
    streams=json.loads(probe.stdout)['streams']
    video=next(s for s in streams if s['codec_type']=='video')
    issues=[]
    if video['width']*16 != video['height']*9:
        issues.append('formaat controleren')
    if not any(s['codec_type']=='audio' for s in streams):
        issues.append('geen audiospoor')
    result=run(['ffmpeg','-nostdin','-hide_banner','-xerror','-i',str(path),
                '-vf','scale=270:480,freezedetect=n=-50dB:d=1.2',
                '-af','volumedetect','-f','null','-'],capture_output=True,check=True)
    log=result.stderr.decode(errors='replace')
    if 'max_volume: -91.0 dB' in log:
        issues.append('mogelijk stil geluid')
    for start in re.findall(r'freeze_start: ([\d.]+)',log):
        issues.append('weinig beweging vanaf '+start+' s')
    run(['ffmpeg','-v','error','-nostdin','-y','-i',str(path),
         '-vf','trim=duration=1.51,fps=4:start_time=0:round=up,scale=180:320,tile=6x1',
         '-frames:v','1',str(out)],check=True)
    return issues

def main():
    if len(sys.argv)<3:
        raise SystemExit(__doc__)
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    seen={}
    for i,arg in enumerate(sys.argv[2:],1):
        path=Path(arg)
        try:
            key=hashlib.sha256(path.read_bytes()).hexdigest()
            if key in seen:
                print(path.name,'exact duplicaat van',seen[key])
                continue
            issues=check(path,out/f'{i:02d}-{path.stem}-opening.jpg')
            seen[key]=path.name
            print(path.name,' | '.join(issues) or 'geen technische signalen')
        except (OSError,ValueError,StopIteration,KeyError,CalledProcessError) as exc:
            print(path.name,'controle mislukt',repr(exc))
if __name__=='__main__':
    main()
