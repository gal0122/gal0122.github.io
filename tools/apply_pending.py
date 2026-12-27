"""예약 변경: galch/pending/YYYY-MM-DD/ 안의 파일을 그 날짜(한국 시간)부터 galch/ 의 같은 경로에 덮어씀.
make_column_boards.py 와 build_site.py 가 시작할 때 부름 (작업 폴더 W 의 복사본에만 적용됨).
날짜가 지난 뒤에는 그 파일들을 galch/ 원본으로 옮기고 pending 폴더를 지워 둘 것."""
import os, re, shutil, datetime


def apply(S, today=None):
    today = today or os.environ.get('GAL_TODAY') or datetime.datetime.now(
        datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d')
    base = os.path.join(S, 'galch', 'pending')
    done = []
    if not os.path.isdir(base):
        return done
    for d in sorted(os.listdir(base)):
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', d) or d > today:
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
