import os, subprocess, shutil, json
SRC='/home/claude/v2/src'; OUT='/home/claude/v2/hex'; os.makedirs(OUT,exist_ok=True)
BAL=[("ALFA","A","IMPULSO","3"),("BETA","B","VELOCIDAD","28"),("GAMMA","G","ORIENTAR","90"),
     ("DELTA","D","VUELTAS","16"),("EPSILON","E","ENERGIA","100"),("ZETA","Z","ALTITUD","415")]
def build(name, code, lcd):
    d=f'/home/claude/v2/build/{name}'; os.makedirs(d,exist_ok=True)
    if not os.path.exists(d+'/node_modules'): os.symlink('/home/claude/mb/node_modules', d+'/node_modules')
    shutil.copy('/home/claude/mb/brujula/package.json', d)
    deps={"core":"*","radio":"*"}
    if lcd: deps.update({"i2cLCD1602":"file:/home/claude/mb/lcdext","microphone":"*"})
    json.dump({"name":name,"version":"0.0.1","dependencies":deps,"files":["main.ts"],"supportedTargets":["microbit"],"preferredEditor":"tsprj"},open(d+'/pxt.json','w'))
    open(d+'/main.ts','w').write(code)
    if lcd and not os.path.exists(d+'/pxt_modules/microphone'):
        shutil.rmtree(d+'/pxt_modules',ignore_errors=True); shutil.copytree('/home/claude/mb/baliza/pxt_modules', d+'/pxt_modules', symlinks=True)
    subprocess.run(['node','/tmp/runpxt.js','install'],cwd=d,capture_output=True,text=True,timeout=600)
    r=subprocess.run(['node','/tmp/runpxt.js','build'],cwd=d,capture_output=True,text=True,timeout=600)
    ok=os.path.exists(d+'/built/binary.hex')
    if ok: shutil.copy(d+'/built/binary.hex', f'{OUT}/{name}.hex')
    err=[l for l in (r.stdout+r.stderr).splitlines() if 'error' in l.lower()]
    print(name, 'OK' if ok else 'FALLO', err[:3])
bt=open(SRC+'/baliza.ts').read()
for n,l,p,num in BAL:
    build('baliza-'+n.lower(), bt.replace('__NOMBRE__',n).replace('__LETRA__',l).replace('__PALABRA__',p).replace('__NUMERO__',num), True)
tt=open(SRC+'/brujula.ts').read()
for e in range(1,7): build(f'brujula-equipo{e}', tt.replace('__EQUIPO__',str(e)), False)
build('omega', open(SRC+'/omega.ts').read(), True)
build('base', open(SRC+'/base.ts').read(), False)
