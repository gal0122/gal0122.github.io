"""예약 변경: galch/pending/YYYY-MM-DD/ (또는 YYYY-MM-DDTHH/ = 그날 HH시부터) 안의 파일을 그때(한국 시간)부터 galch/ 의 같은 경로에 덮어씀.
GAL_TODAY 로 날짜를 정해 미리 볼 때는 시각은 무시하고 날짜만 비교함.
make_column_boards.py 와 build_site.py 가 시작할 때 부름 (작업 폴더 W 의 복사본에만 적용됨).
날짜가 지난 뒤에는 그 파일들을 galch/ 원본으로 옮기고 pending 폴더를 지워 둘 것."""
import os, re, shutil, datetime


def apply(S, today=None):
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    fixed = os.environ.get('GAL_TODAY')
    stamp = (fixed + 'T23') if fixed else now.strftime('%Y-%m-%dT%H')   # 비교용 'YYYY-MM-DDTHH'
    base = os.path.join(S, 'galch', 'pending')
    done = []
    if not os.path.isdir(base):
        return done
    for d in sorted(os.listdir(base)):
        m = re.fullmatch(r'(\d{4}-\d{2}-\d{2})(?:T(\d{2}))?', d)
        if not m or f"{m.group(1)}T{m.group(2) or '00'}" > stamp:
            continue
        root = os.path.join(base, d)
        for dirpath, _, files in os.walk(root):
            for f in files:
                src = os.path.join(dirpath, f)
                dst = os.path.join(S, 'galch', os.path.relpath(src, root))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(src, dst)
                done.append(f'{d}:{os.path.relpath(src, root)}')
    return done
