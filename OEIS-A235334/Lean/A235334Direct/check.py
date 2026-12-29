"""Recompile the direct proof, replay the kernel, and check all 277 reports."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
REV = '0df444a360eaa60ab8c11dca51a86af692955474'
NAME = 'A235334Direct'
EXPECTED = 277
AXIOMS = {'propext', 'Quot.sound', 'Classical.choice'}
FLAGS = ['-j4', '-DwarningAsError=true', '-DautoImplicit=false', '-DrelaxedAutoImplicit=false']

def require(ok, why):
    if not ok:
        raise SystemExit(why)

def read(path):
    return path.read_text(encoding='utf-8')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate_source():
    proof = read(ROOT / (NAME + '.lean'))
    names, stack = [], []
    for line in proof.splitlines():
        if line.startswith('namespace '):
            stack.append(line.split()[1])
        elif line.startswith('end '):
            require(stack.pop() == line.split()[1], 'Unbalanced namespaces')
        elif line.startswith(('lemma ', 'theorem ')):
            names.append('.'.join(stack + [line.split()[1]]))
    require(not stack and len(set(names)) == len(names) == EXPECTED, 'Theorem count mismatch')
    imports = re.findall('^import (.*)$', proof, flags=re.M)
    require(imports and all(i.startswith('Mathlib.') for i in imports), 'Extra import')
    require(not re.search(r'\b(sorry\w*|admit|axiom|native_decide|unsafe|run_tac|set_option|OMA|R2|H1|H2|H3)\b', proof), 'Unexpected dependency or construct')
    spec = read(ROOT / 'evidence' / 'Target.txt').strip()
    require('theorem conjecture : '+spec+' := by' in proof, 'Problem statement mismatch')
    require('example : '+spec+' :=\n  A235334.conjecture' in read(ROOT/'Target.lean'), 'Target test mismatch')
    audit = 'import '+NAME+'\n'+''.join('#print axioms '+n+'\n' for n in names)
    require(audit == read(ROOT/'AuditModules.lean'), 'Audit inventory mismatch')
    return names

def validate_logs(d, names):
    reports = read(d/'AuditModules.log').strip().splitlines()
    require(len(reports) == len(names), 'Unexpected report count')
    for name, line in zip(names, reports):
        if line == f"'{name}' does not depend on any axioms":
            continue
        m = re.fullmatch(r"'([^']+)' depends on axioms: \[([^\]]*)\]",line)
        require(m and m[1] == name and set(m[2].split(', ')) <= AXIOMS, line)
    deps = read(d/'Dependency.log').splitlines()
    require(len(deps)==15 and all(s.startswith('REACHABLE A235334.') for s in deps), 'Incomplete dependency test')
    for n in ('manuscript','conjecture','classification','Six.appendixA'):
        require('A235334.'+n+' ' in read(d/'Target.log'), 'Missing target '+n)
    require('replaying '+NAME in read(d/'Replay.log'), 'Missing replay')
    meta = json.loads(read(d/'result.json'))
    require(meta['source_sha256']==sha(ROOT/(NAME+'.lean')) and meta['mathlib']==REV, 'Source or version mismatch')
    require(meta['exits']==[0]*5 and 'version 4.33.1,' in meta['lean'], 'Build failure')
    print('PASS',len(reports),'axiom reports, target types, dependency trace, kernel replay',flush=True)

def run():
    ap = argparse.ArgumentParser()
    ap.add_argument('--records',action='store_true',help='verify saved records without running Lean')
    ap.add_argument('--local-mathlib',type=Path,help='use a prebuilt Mathlib git checkout and current LEAN_PATH')
    args = ap.parse_args()
    names = validate_source()
    if args.records:
        for row in read(ROOT/'SHA256SUMS.txt').splitlines():
            expected, name = row.split('  ',1)
            require(sha(ROOT/name) == expected, 'Checksum mismatch for '+name)
        validate_logs(ROOT/'evidence', names)
        print('Saved evidence only. No compiler was invoked.')
        return
    env = dict(os.environ)
    if args.local_mathlib:
        rev = subprocess.check_output(['git','-C',str(args.local_mathlib),'rev-parse','HEAD'],text=True).strip()
        require(rev == REV, 'Mathlib git revision mismatch')
    else:
        packages = json.loads(read(ROOT/'lake-manifest.json'))['packages']
        require(any(p['name']=='mathlib' and p['rev']==REV for p in packages), 'Mathlib checkout mismatch')
        probe = "import json,os;print(json.dumps({k: os.environ[k] for k in ('LEAN_PATH', 'PATH')}))"
        env.update(json.loads(subprocess.check_output(
            ['lake','env',sys.executable,'-c',probe],cwd=ROOT,text=True)))
        os.environ['PATH'] = env['PATH']
    version = subprocess.check_output(['lean','--version'],cwd=ROOT,env=env,text=True).strip()
    require('version 4.33.1,' in version,'Wrong Lean version')
    dest = ROOT/'local-check'
    dest.mkdir(exist_ok=True)
    summary = dict(lean=version,mathlib=REV,source_sha256=sha(ROOT/(NAME+'.lean')),commands=[],exits=[])
    print(version,flush=True)
    with tempfile.TemporaryDirectory(prefix='verify_',dir=ROOT) as td:
        env['LEAN_PATH'] = td+os.pathsep+env['LEAN_PATH']
        jobs = [('Compile',['lean',*FLAGS,'-o',str(Path(td)/(NAME+'.olean')),NAME+'.lean']),
                ('Replay',['leanchecker','-v',NAME])]
        jobs.extend((x,['lean',*FLAGS,x+'.lean']) for x in ('Target','AuditModules','Dependency'))
        for label, cmd in jobs:
            print('Checking',label,flush=True)
            proc = subprocess.run(cmd,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            out = proc.stdout.decode('utf-8',errors='replace').replace('\r\n','\n')
            log = dest/(label+'.log')
            log.write_text(out,encoding='utf-8')
            summary['commands'].append([s.replace(td,'<temporary-directory>') for s in cmd])
            summary['exits'].append(proc.returncode)
            (dest/'result.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
            require(proc.returncode==0,'Failed. See '+str(log))
    validate_logs(dest,names)
    print('Fresh compilation passed.')

if __name__=='__main__':
    run()
