"""Package the optional IDE-01 study as a local-only, single HTML review copy.
Run from the website_ide checkout with Python 3 after the studio build.
No toolchain SHA, source files, deployed site or production policy are changed.
"""
from pathlib import Path
import base64
import gzip
import hashlib
import json
import re
import sys

dist = Path('apps/ide/dist/studio')
assets = dist / 'assets'
bundle, = (dist / 'toolchain').iterdir()


def only(pattern):
    item, = assets.glob(pattern)
    return item.read_text(encoding="utf-8")


def b64(data):
    return base64.b64encode(data).decode('ascii')


def digest(data):
    return "'sha256-" + b64(hashlib.sha256(data.encode()).digest()) + "'"


def js(text):
    return json.dumps(text).replace('</', '<\\/')


# The compiler still verifies the pinned manifest and every decoded file.
# Put the bytes in an inert data block. Materialize the compiler only on Run.
payload = {p.name: b64(gzip.compress(p.read_bytes(), compresslevel=9, mtime=0))
           for p in sorted(bundle.iterdir()) if p.is_file()}
loader = r"""
globalThis.fetch = async (url) => {
  const part = new URL(url).pathname.split('/').pop();
  if (!Object.hasOwn(__files,part)) throw new Error('Not in the local compiler bundle');
  const data = atob(__files[part]);
  const bytes = new Uint8Array(data.length);
  for (let i=0; i<data.length; ++i) bytes[i] = data.charCodeAt(i);
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
  return new Response(stream, {headers:{'Content-Type':'application/octet-stream'}});
};
"""
compiler = only('compiler-worker-*.js')
compiler, count = re.subn(r'import\([`"]\./bundle-[\w-]+\.js[`"]\)', 'import(__llvm)', compiler)
assert count == 1, 'Compiler chunk has changed, review before packaging'
runner = only('runner-worker-*.js')
app = only('studio-*.js')
for worker in ('compiler', 'runner'):
    path = r'new URL\([`"]/assets/' + worker + r'-worker-[\w-]+\.js[`"],[`"]{2}\+import.meta.url\)'
    app, count = re.subn(path, '__' + worker + 'Worker()', app)
    assert count == 1, 'Worker reference has changed, review before packaging'
# A file: review copy needs classic blob workers. Link the module exports
# at pack time. Vite’s empty Node-only fallback is not used by the browser.
module = only('bundle-*.js')
exports = re.search(r'export\{([^}]+)\};?\s*$',module)
assert exports, "Revisit the generated module"
names = {}
for pair in exports.group(1).split(','):
    internal,public = pair.split(' as ')
    assert re.fullmatch(r'\w+',internal) and re.fullmatch(r'\w+',public)
    names[public] = internal
assert {'Exit','commands'} <= names.keys()
loader += '\nconst __llvm = (async function(){ "use strict";\n' + module[:exports.start()]
loader += '\nreturn {Exit:'+names['Exit']+',commands:'+names['commands']+'};});\n'
compiler = compiler.replace('import(__llvm)', '__llvm()')
app,count = re.subn(r'(__[a-z]+Worker\(\),\{type:)`module`', r'\1`classic`',app)
assert count == 2, 'Review worker modes before packaging'
bootstrap = """
const __module = parts => URL.createObjectURL(new Blob(parts,{type:"text/javascript"}));
let __compilerUrl;
const __runnerUrl = __module([%s]);
function __runnerWorker(){return __runnerUrl}
function __compilerWorker(){
  if(!__compilerUrl){
    __compilerUrl=__module(["const __files=",document.getElementById("packed").textContent,
     ";",%s,%s]);
  }
  return __compilerUrl;
}
""" % tuple(map(js,(runner,loader,compiler)))
script = (bootstrap+app).replace('</script','<\\/script')
css = only('studio-*.css')
licenses = ['Klisson • Signal sweep • IDE-01 study',
            'Source: https://github.com/Klisson-net/website_ide/tree/'+sys.argv[2],
            'Klisson name and emblem are reserved. Example C code is MIT-0.',
            'Offline packaging for review. Runs locally with the bundled compiler.']
for pattern in ['LICENSE', 'apps/ide/node_modules/react/LICENSE',
                'apps/ide/node_modules/react-dom/LICENSE',
                'node_modules/.pnpm/scheduler@*/node_modules/scheduler/LICENSE',
                'node_modules/.pnpm/*bjorn*/node_modules/@bjorn3/browser_wasi_shim/LICENSE-MIT',
                'node_modules/.pnpm/vite@*/node_modules/vite/LICENSE.md']:
    path, = Path('.').glob(pattern)
    licenses.extend([str(path),path.read_text(encoding="utf-8")])
licenses.append((bundle/'NOTICES.txt').read_text(encoding="utf-8"))
policy = ("default-src 'none'; script-src " + digest(script) +
          " 'wasm-unsafe-eval' blob:; style-src " + digest(css) +
          "; worker-src blob:; connect-src 'none'; img-src data:; object-src 'none'; base-uri 'none'; form-action 'none'")
html = f"""<!doctype html>
<html lang="en" dir="ltr"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{policy}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Klisson</title><link rel="icon" href="data:,">
<style>{css}</style></head>
<body><div id="root"></div>
<script type="application/json" id="notices">{js(chr(10).join(licenses))}</script>
<script type="application/json" id="packed">{json.dumps(payload,separators=(',',':'))}</script>
<script type="module">{script}</script>
</body></html>"""
Path(sys.argv[1]).write_bytes(html.encode())
print('Single HTML bytes',len(html.encode()),'with',len(payload),'verified bundle inputs')
print('SHA-256',hashlib.sha256(html.encode()).hexdigest())
