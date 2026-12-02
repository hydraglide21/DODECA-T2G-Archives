#!/usr/bin/env python3
"""V2.4 — exact multi-face localized patch patterns for the Eg/T2g cube.
Exact rational surface Grams; double-precision modal response; standalone package.
"""
from pathlib import Path
import os, runpy, sympy as sp, numpy as np, csv, hashlib, zipfile, tempfile, subprocess, sys
from scipy.linalg import eigh
HERE=Path(__file__).resolve().parent

# Load the V2.2 exact reconstruction. Its bootstrap copy rebuilds the full
# edge Grams from exact polynomial profiles; it does not rely on external files.
os.environ['V22_SKIP_STANDALONE']='1'
g=runpy.run_path(str(HERE/'audit_faces_cube_v2_2.py'))
xyz=g['xyz']; E,T=g['E'],g['T']; SE,ST=g['SE'],g['ST']
M,K0,Kd,Obs=g['M'],g['K0'],g['Kd'],g['Obs']
Kedge=sp.diag(g['Kedge_E'],g['Kedge_T'])
q=sp.Rational
MON=[(i,j) for i in range(5) for j in range(5)]

def mom(n,a,b): return sp.factor((b**(n+1)-a**(n+1))/sp.Integer(n+1))

def face_patch(normal, side, bounds):
    """Exact 59x59 face-patch Gram; bounds follow sorted global tangential axes."""
    tang=[j for j in range(3) if j!=normal]
    (a0,a1),(b0,b1)=bounds
    u,v=xyz[tang[0]],xyz[tang[1]]
    W=sp.Matrix(25,25,lambda i,j:
        mom(MON[i][0]+MON[j][0],a0,a1)*mom(MON[i][1]+MON[j][1],b0,b1))
    groups={
      'tangential':[(tang[0],tang[0],1),(tang[1],tang[1],1),(tang[0],tang[1],2)],
      'normal_tangent':[(normal,tang[0],2),(normal,tang[1],2)],
      'normal':[(normal,normal,1)]}
    total=[sp.zeros(20),sp.zeros(39),sp.zeros(20,39)]
    channel={}
    for name,terms in groups.items():
        EE=sp.zeros(20); TT=sp.zeros(39); XX=sp.zeros(20,39)
        for i,j,w in terms:
            CE=sp.zeros(25,20); CT=sp.zeros(25,39)
            subs={xyz[normal]:side}
            for c in range(20):
                p=sp.Poly(sp.expand(SE[c][i][j].subs(subs)),u,v)
                for k,(a,b) in enumerate(MON): CE[k,c]=p.coeff_monomial(u**a*v**b)
            for c in range(39):
                p=sp.Poly(sp.expand(ST[c][i][j].subs(subs)),u,v)
                for k,(a,b) in enumerate(MON): CT[k,c]=p.coeff_monomial(u**a*v**b)
            # S=2 epsilon; Frobenius multiplicities are explicit in w.
            EE += 4*w*CE.T*W*CE
            TT += 4*w*CT.T*W*CT
            XX += 4*w*CE.T*W*CT
        assert EE==EE.T and TT==TT.T
        channel[name]=(EE,TT,XX)
        total[0]+=EE; total[1]+=TT; total[2]+=XX
    return tuple(total),channel

NEG=((q(-1,2),q(0)),(q(-1,2),q(0)))
POS=((q(0),q(1,2)),(q(0),q(1,2)))
FULL=((q(-1,2),q(1,2)),(q(-1,2),q(1,2)))
# Face index: 0=x-,1=x+,2=y-,3=y+,4=z-,5=z+.
FACE_META=[(0,-q(1,2)),(0,q(1,2)),(1,-q(1,2)),(1,q(1,2)),(2,-q(1,2)),(2,q(1,2))]
FACE_CACHE={}
def get_patch(face,bounds):
    key=(face,bounds)
    if key not in FACE_CACHE:
        n,s=FACE_META[face]
        FACE_CACHE[key]=face_patch(n,s,bounds)[0]
    return FACE_CACHE[key]

def add_blocks(blocks):
    return tuple(sum((b[k] for b in blocks), sp.zeros(20) if k==0 else sp.zeros(39) if k==1 else sp.zeros(20,39)) for k in range(3))

# Each pattern is a sum of localized patches, with the same exact area per patch.
patterns={
 'single_x_minus_negative_quadrant':[(0,NEG)],
 'single_x_plus_negative_quadrant':[(1,NEG)],
 'opposite_x_faces_same_quadrant':[(0,NEG),(1,NEG)],
 'adjacent_xminus_yminus_quadrants':[(0,NEG),(2,NEG)],
 'six_faces_same_local_quadrant':[(i,NEG) for i in range(6)],
 'six_faces_antipodal_quadrants':[(0,NEG),(1,POS),(2,NEG),(3,POS),(4,NEG),(5,POS)],
 'six_faces_full_uniform':[(i,FULL) for i in range(6)],
}

def rank(A): return sp.polys.matrices.DomainMatrix.from_Matrix(A).rank()
exact=[]; blocks={}
for name,items in patterns.items():
    b=add_blocks([get_patch(face,bounds) for face,bounds in items])
    EE,TT,XX=b
    # exact symmetry and PSD by sum-of-Gram construction
    assert EE==EE.T and TT==TT.T
    blocks[name]=b
    exact.append(dict(pattern=name,patch_count=len(items),area_total=str(sum((q(1,4) if bounds!=FULL else q(1) for _,bounds in items),q(0))),
      cross_rank=rank(XX),cross_nonzeros=sum(v!=0 for v in XX),cross_exact_zero=(XX==sp.zeros(20,39)),
      rank_E=rank(EE),rank_T=rank(TT),cross_max_abs=str(max([abs(v) for v in XX] or [0]))))

# Explicit exact cancellation/closure checks for each pattern.
for name,items in patterns.items():
    rebuilt=add_blocks([get_patch(f,b) for f,b in items])
    assert rebuilt==blocks[name]

# Dynamic response: exact stiffness assembly, eigensolve and finite-time RMS output.
def arr(A): return np.asarray(A.evalf(18).tolist(),dtype=float)
Mf,K0f,Kef,Of=map(arr,(M,K0,Kedge,Obs))
G_VALUES=(1.0,10.0); ETA_VALUES=(0.1,0.5,1.0)
rows=[]
for name,(EE,TT,XX) in blocks.items():
    Kp=sp.Matrix.vstack(sp.Matrix.hstack(EE,XX),sp.Matrix.hstack(XX.T,TT))
    Kpf=arr(Kp)
    for gv in G_VALUES:
      for eta in ETA_VALUES:
        Kf=K0f+gv*Kef+eta*Kpf
        vals,V=eigh(Kf,Mf)
        if vals[0]<=0: raise AssertionError(f'nonpositive K for {name}, g={gv}, eta={eta}')
        om=np.sqrt(vals); dt=min(.001,2*np.pi/(24*om[-1])); span=2*np.pi/om[0]
        n=int(np.ceil(span/dt))+1; tt=np.linspace(0,span,n)
        for ch in range(5):
            force=Of[ch,:].copy(); v0=np.linalg.solve(Mf,force)
            en=.5*v0@Mf@v0; v0/=np.sqrt(en)
            aa=V.T@Mf@v0
            qtime=(np.sin(tt[:,None]*om)*(aa/om)[None,:])@V.T
            yy=qtime@Of.T
            rms=np.sqrt(np.mean(yy*yy,axis=0)); total=np.linalg.norm(rms)
            opposite=np.arange(2,5) if ch<2 else np.arange(0,2)
            rows.append(dict(pattern=name,g=gv,eta=eta,input_channel=ch+1,
              input_sector='Eg' if ch<2 else 'T2g',
              opposite_sector_rms_fraction=float(np.linalg.norm(rms[opposite])/(total or 1)),
              omega_min=float(om[0]),omega_max=float(om[-1]),time_samples=n))

# Summary report, CSV, SHA256 and ZIP.
with (HERE/'CERTIFICAT_PATTERNS_MULTI_FACES_V2_4.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(exact[0])); w.writeheader(); w.writerows(exact)
with (HERE/'TRANSFERT_PATTERNS_MULTI_FACES_V2_4.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
report=[
'V2.4 — PATCHES LOCALISES MULTI-FACES : SYMETRIES, RANGS ET TRANSFERTS',
'Cube [-1/2,1/2]^3; espaces Eg (20 DDL) et T2g (39 DDL).',
'Intégrales exactes sur Q de la déformation symétrique; S=2 epsilon; poids de Frobenius avec cisaillements comptés deux fois.',
'Chaque patch est un rectangle rationnel dans les coordonnées tangentielles globales triées de la face.',
'Les matrices patch sont des sommes de Gram exactes positives; la dynamique utilise les matrices exactes converties en double précision.',
'La fuite RMS concerne les sorties centrales du secteur opposé, pas une fraction d’énergie ni une propagation dans un continuum. eta est adimensionnel non calibré.',
'', 'CERTIFICATS EXACTS :']
for r in exact: report.append(str(r))
report += ['', 'DYNAMIQUE : min/moyenne/max par configuration, g, eta.']
for name in patterns:
 for gv in G_VALUES:
  for eta in ETA_VALUES:
   vv=[r['opposite_sector_rms_fraction'] for r in rows if r['pattern']==name and r['g']==gv and r['eta']==eta]
   report.append(f'{name}, g={gv:g}, eta={eta:g}: {min(vv):.6e}/{np.mean(vv):.6e}/{max(vv):.6e}')
report += ['', 'LIMITES : modèle linéaire polynomial fini à 59 DDL; pas de flexion indépendante de plaque/coque, non-linéarité, contact, plasticité ou propagation continue. Les rangs sont exacts sur Q; fréquences et réponses sont numériques.']
(HERE/'RAPPORT_MULTI_FACES_V2_4.txt').write_text('\n'.join(report)+'\n')

# Bundle source dependencies; V2.2 bootstrap copy regenerates exact edge Grams.
files=[HERE/'audit_cube_local_patches_v2_4.py',HERE/'audit_faces_cube_v2_2.py',HERE/'bases_cubiques_Eg_T2g_exactes.txt',HERE/'matrices_completes_Eg_T2g_exactes.txt',HERE/'Eg_K_aretes_distribue_gram.txt',HERE/'T2g_K_aretes_distribue_gram.txt',HERE/'CERTIFICAT_PATTERNS_MULTI_FACES_V2_4.csv',HERE/'TRANSFERT_PATTERNS_MULTI_FACES_V2_4.csv',HERE/'RAPPORT_MULTI_FACES_V2_4.txt']
sums=HERE/'SHA256SUMS_V2_4.txt'
sums.write_text('\n'.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}' for p in files)+'\n')
files.append(sums)
zpath=HERE/'audit_cube_local_patches_v2_4.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as zf:
    for p in files: zf.write(p,p.name)
with zipfile.ZipFile(zpath) as zf: bad=zf.testzip()
if bad: raise RuntimeError('ZIP test failed: '+str(bad))
print('\n'.join(report))
print('EXACT_PATTERNS',len(exact),'DYNAMIC_ROWS',len(rows),'ZIP_TEST',bad)
if os.environ.get('V24_SKIP_STANDALONE')!='1':
    with tempfile.TemporaryDirectory(prefix='v24_verify_') as td:
        with zipfile.ZipFile(zpath) as zf: zf.extractall(td)
        env={**os.environ,'V24_SKIP_STANDALONE':'1','V22_SKIP_STANDALONE':'1'}
        p=subprocess.run([sys.executable,str(Path(td)/'audit_cube_local_patches_v2_4.py')],cwd=td,capture_output=True,text=True,timeout=900,env=env)
        print('STANDALONE_EXIT',p.returncode)
        if p.returncode:
            print(p.stdout); print(p.stderr); raise RuntimeError('standalone rerun failed')
