import pymupdf, os, sys, warnings
warnings.filterwarnings('ignore')
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for fn in sorted(os.listdir(src)):
    if not fn.endswith('.pdf'): continue
    out = os.path.join(dst, fn[:-4] + '.txt')
    if os.path.exists(out): continue
    try:
        doc = pymupdf.open(os.path.join(src, fn))
    except Exception as e:
        print('ERR', fn, e); continue
    pages = []
    for page in doc:
        w = page.rect.width
        blocks = sorted(page.get_text('blocks'), key=lambda b: (int(b[0] // (w / 4)), b[1]))
        pages.append('\n'.join(b[4] for b in blocks))
    open(out, 'w').write('\n'.join(pages))
    print(fn, len(doc))
