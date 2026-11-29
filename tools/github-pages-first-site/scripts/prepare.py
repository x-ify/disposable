"""Create a new guide or example folder. No installs, network, or Git operations."""
from pathlib import Path
import argparse,json,shutil,sys

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kind',choices=['guide','example'],default='guide')
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    target=args.output.expanduser().absolute()
    if target.exists():
        print('출력 폴더가 이미 있어요. 덮어쓰지 않았습니다. 새 폴더를 지정하세요.',file=sys.stderr)
        return 2
    source=Path(__file__).resolve().parents[1]/'assets'
    names=['index.html','style.css','app.js'] if args.kind=='guide' else ['index.html']
    inputs=[source/'guide'/n for n in names] if args.kind=='guide' else [source/'site.html']
    if not all(p.is_file() for p in inputs):
        print('동봉 파일이 빠져 있어요. 완전한 스킬 폴더를 다시 준비하세요.',file=sys.stderr)
        return 2
    try:
        target.mkdir(parents=True,exist_ok=False)
        for name,path in zip(names,inputs):
            with (target/name).open('xb') as out:out.write(path.read_bytes())
    except OSError as error:
        print('파일 준비를 완료하지 못했습니다: '+str(error),file=sys.stderr)
        return 2
    print(json.dumps({'kind':args.kind,'directory':str(target),'files':names,'remote_deployment':'not performed'},ensure_ascii=False))
    return 0
if __name__=='__main__':sys.exit(main())
