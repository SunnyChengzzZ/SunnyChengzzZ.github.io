from pathlib import Path

root = Path('.')
changed = 0


def replace_bytes(p, reps):
    global changed
    if not p.exists():
        return
    b = p.read_bytes()
    orig = b
    for a, c in reps:
        b = b.replace(a.encode(), c.encode())
    if b != orig:
        p.write_bytes(b)
        changed += 1


for group in ('cet4', 'cet6'):
    for p in (root / group).rglob('*.html'):
        replace_bytes(p, [
            (f'src="/{group}/sw-register.js"', f'src="/ELSH/{group}/sw-register.js"')
        ])
    replace_bytes(root / group / 'sw-register.js', [
        (f"'/{group}/sw.js'", f"'/ELSH/{group}/sw.js'"),
        (f"'/{group}/'", f"'/ELSH/{group}/'"),
    ])
    reps = [
        (f'"/{group}', f'"/ELSH/{group}'),
        (f"'/{group}", f"'/ELSH/{group}"),
    ]
    if group == 'cet4':
        reps.append(("const CACHE = 'cet4-pages-v19';", "const CACHE = 'cet4-pages-v20';"))
    else:
        reps.append(("const CACHE = 'cet6-pages-v11';", "const CACHE = 'cet6-pages-v12';"))
    replace_bytes(root / group / 'sw.js', reps)

print(f'changed files: {changed}')
