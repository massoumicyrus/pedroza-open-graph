#!/usr/bin/env python3
"""Execute contracts/contracts.json live, call by call, and record exactly what was sent and what came back.
  python3 tools/run_contracts.py [--only 1-30]
Writes contracts/replies/<n>.txt (full reply body), contracts/results.json, CONTRACTS.md.
The owner key is read from ~/.misc-sheets-key and never written to any output (shown as {{KEY}})."""
import json, os, re, sys, time, hashlib, subprocess, urllib.parse as up, datetime, argparse
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
D = os.path.join(ROOT, 'contracts')
ap = argparse.ArgumentParser(); ap.add_argument('--only', default=None); a = ap.parse_args()
spec = json.load(open(os.path.join(D, 'contracts.json')))
RES = os.path.join(D, 'results.json')
res = json.load(open(RES)) if os.path.exists(RES) else {}
KEY = open(os.path.expanduser('~/.misc-sheets-key')).read().strip()
os.makedirs(os.path.join(D, 'replies'), exist_ok=True)
lo, hi = (map(int, a.only.split('-')) if a.only else (1, 10**6))

def dig(v, path):
    for p in path.split('.'):
        v = v[int(p)] if isinstance(v, list) else v[p]
    return v

def fill(x, key):
    """Resolve {{...}}. A string that is exactly one token becomes that value (may be an object)."""
    if isinstance(x, dict): return {k: fill(v, key) for k, v in x.items()}
    if isinstance(x, list): return [fill(v, key) for v in x]
    if not isinstance(x, str): return x
    def val(tok):
        if tok == 'KEY': return key
        if tok.startswith('sha2:'): return hashlib.sha256(tok[5:].encode()).hexdigest()[:2]
        m = re.match(r'row:(\d+)\.([^|]+)(\|url)?$', tok)
        r = res[m.group(1)]; v = dig(json.loads(r['reply']), m.group(2))
        return up.quote(v, safe='') if m.group(3) else v
    m = re.fullmatch(r'\{\{([^}]+)\}\}', x)
    if m: return val(m.group(1))
    return re.sub(r'\{\{([^}]+)\}\}', lambda m: (lambda v: v if isinstance(v, str) else json.dumps(v))(val(m.group(1))), x)

for c in spec['calls']:
    n = c['n']
    if not lo <= n <= hi: continue
    url, headers, body = fill(c['url'], KEY), fill(c['headers'], KEY), fill(c['body'], KEY)
    cmd = ['curl', '-sS', '-m', '120', '-A', 'curl/8', '-X', c['method'], '-D', '/dev/stderr', '-o', '-', '-w', '\n__STATUS__%{http_code} %{time_total}']
    for k, v in headers.items(): cmd += ['-H', '%s: %s' % (k, v)]
    if body is not None: cmd += ['--data-binary', json.dumps(body, ensure_ascii=False)]
    cmd.append(url)
    at = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    for t in range(6):
        p = subprocess.run(cmd, capture_output=True)
        if b'__STATUS__503' not in p.stdout and b'__STATUS__429' not in p.stdout: break
        time.sleep(10 * (t + 1))
    out = p.stdout.decode('utf-8', 'replace')
    reply, _, tail = out.rpartition('\n__STATUS__')
    status, secs = (tail.split() + ['0', '0'])[:2]
    ctype = next((l.split(':', 1)[1].strip() for l in p.stderr.decode('utf-8', 'replace').splitlines() if l.lower().startswith('content-type:')), '')
    open(os.path.join(D, 'replies', '%02d.txt' % n), 'w').write(reply)
    shown = {k: ('{{KEY}}' if v == KEY else v) for k, v in headers.items()}
    res[str(n)] = {'n': n, 'at': at, 'status': int(status), 'ms': round(float(secs) * 1000), 'content_type': ctype, 'bytes': len(reply.encode()),
                   'sent': {'method': c['method'], 'url': url.replace(KEY, '{{KEY}}'), 'headers': shown, 'body': body},
                   'ok': int(status) == c['expect_status'], 'retries': t, 'reply': reply}
    print(n, c['method'], status, res[str(n)]['ms'], 'ms', 'OK' if res[str(n)]['ok'] else 'UNEXPECTED (expected %s)' % c['expect_status'], reply[:160].replace('\n', ' '))
    json.dump(res, open(RES, 'w'), indent=1, ensure_ascii=False)
assert KEY not in open(RES).read()
