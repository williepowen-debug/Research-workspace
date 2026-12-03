# Read-only full bookmark listing for WALTER's KRE/QQQ sweep. Never touches seen/pending files.
import sys, json, time
sys.path.insert(0, '/home/willi/Research-workspace/AGENTS/WALTER/tools')
import x_bookmarks_scan as x
env = x.load_env()
uid, tok = env['X_USER_ID'], env['X_BOOKMARK_ACCESS_TOKEN']
out, pt, pages = [], None, 0
while pages < 110:
    try:
        data, users, media, meta = x.api_get_bookmarks(uid, tok, pt)
    except Exception as e:
        if '401' in str(e) and pages == 0:
            tok, rt = x.refresh_access_token(env['X_CLIENT_ID'] if 'X_CLIENT_ID' in env else env.get('X_BOOKMARK_CLIENT_ID'), env['X_BOOKMARK_REFRESH_TOKEN'], env.get('X_CLIENT_SECRET') or env.get('X_BOOKMARK_CLIENT_SECRET'))
            x.rewrite_env({'X_BOOKMARK_ACCESS_TOKEN': tok, 'X_BOOKMARK_REFRESH_TOKEN': rt}); continue
        print('STOP', type(e).__name__, str(e)[:200]); break
    pages += 1
    for b in data:
        p = x.parse_bookmark(b, users, media)
        out.append(p)
    pt = meta.get('next_token')
    if not pt: break
    time.sleep(1)
json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str)
print('pages', pages, 'items', len(out), 'more' if pt else 'end-of-list')
