#!/usr/bin/env python3
"""V2.5: exact spatial scan of a rational square patch on one cube face."""
from pathlib import Path
import os, runpy, sympy as sp, numpy as np, csv, hashlib, zipfile, tempfile, subprocess, sys
from scipy.linalg import eigh
HERE=Path(__file__).resolve().parent
os.environ['V24_SKIP_STANDALONE']='1'; os.environ['V22_SKIP_STANDALONE']='1'
g=runpy.run_path(str(HERE/'audit_cube_local_patches_v2_4.py'))
face_patch=g['face_patch']; FACE_META=g['FACE_META']; q=sp.Rational
rank=lambda A: sp.polys.matrices.DomainMatrix.from_Matrix(A).rank()
# 4x4 tessellation of face x=-1/2. Each tile has side 1/4 and area 1/16.
scan=[]; blocks={}
for i in range(4):
 for j in range(4):
  a0=q(-1,2)+q(i,4); a1=a0+q(1,4)
  b0=q(-1,2)+q(j,4); b1=b0+q(1,4)
  (EE,TT,XX),channels=face_patch(0,q(-1,2),((a0,a1),(b0,b1)))
  key=f'tile_{i+1}_{j+1}'; blocks[key]=(EE,TT,XX)
  frob2=sp.factor(sum(v*v for v in XX))
  scan.append(dict(tile=key,i=i+1,j=j+1,u_interval=f'[{a0},{a1}]',v_interval=f'[{b0},{b1}]',area='1/16',cross_rank=rank(XX),cross_nonzeros=sum(v!=0 for v in XX),cross_frobenius_squared=str(frob2),cross_frobenius=float(sp.sqrt(frob2).evalf(12)),rank_E=rank(EE),rank_T=rank(TT)))
# Rank/strength summaries. Choose top tiles by Frobenius norm; ties are kept explicit.
scan_sorted=sorted(scan,key=lambda r:(r['cross_frobenius'],r['cross_rank']),reverse=True)
# Select representative strongest tile and its reflected counterpart, plus center-near tile.
selected=[scan_sorted[0]['tile'],scan_sorted[-1]['tile']]
# Add two geometrically distinct candidates with maximal norm among tiles not yet selected.
for r in scan_sorted:
 if r['tile'] not in selected and len(selected)<4: selected.append(r['tile'])
# Assemble candidates and evaluate RMS cross-sector observation leakage.
base=g['M']; K0=g['K0']; Kd=g['Kd']; Obs=g['Obs']; Kedge=g['Kedge']
def arr(A): return np.asarray(A.evalf(18).tolist(),dtype=float)
Mf,K0f,Kef,Of=map(arr,(base,K0,Kedge,Obs))
rows=[]; dyn_summary=[]
for key in selected:
 EE,TT,XX=blocks[key]
 Kp=sp.Matrix.vstack(sp.Matrix.hstack(EE,XX),sp.Matrix.hstack(XX.T,TT))
 Kpf=arr(Kp)
 for gv in (1.,10.):
  for eta in (.1,.5,1.):
   Kf=K0f+gv*Kef+eta*Kpf
   vals,V=eigh(Kf,Mf)
   if vals[0]<=0: raise AssertionError(f'nonpositive stiffness {key} {gv} {eta}')
   om=np.sqrt(vals); dt=min(.001,2*np.pi/(24*om[-1])); span=2*np.pi/om[0]
   n=int(np.ceil(span/dt))+1; tt=np.linspace(0,span,n)
   leaks=[]
   for ch in range(5):
    force=Of[ch,:].copy(); v0=np.linalg.solve(Mf,force)
    en=.5*v0@Mf@v0; v0/=np.sqrt(en); aa=V.T@Mf@v0
    qt=(np.sin(tt[:,None]*om)*(aa/om)[None,:])@V.T
    yy=qt@Of.T; rms=np.sqrt(np.mean(yy*yy,axis=0)); total=np.linalg.norm(rms)
    opp=np.arange(2,5) if ch<2 else np.arange(0,2)
    leak=float(np.linalg.norm(rms[opp])/(total or 1)); leaks.append(leak)
    rows.append(dict(tile=key,g=gv,eta=eta,input_channel=ch+1,input_sector='Eg' if ch<2 else 'T2g',opposite_sector_rms_fraction=leak,omega_min=float(om[0]),omega_max=float(om[-1]),time_samples=n))
   dyn_summary.append(dict(tile=key,g=gv,eta=eta,mean_leak=float(np.mean(leaks)),max_leak=float(np.max(leaks)),min_leak=float(np.min(leaks))))
# Write artifacts
with (HERE/'SCAN_SPATIAL_EXACT_V2_5.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(scan[0]));w.writeheader();w.writerows(scan)
with (HERE/'TRANSFERT_SPATIAL_V2_5.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with (HERE/'SYNTHESE_DYNAMIQUE_V2_5.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(dyn_summary[0]));w.writeheader();w.writerows(dyn_summary)
report=['V2.5 — CARTOGRAPHIE SPATIALE EXACTE D’UN PATCH SURFACIQUE',
'Face étudiée: x=-1/2. Domaine tangent [-1/2,1/2]^2, pavage 4x4 de 16 carrés rationnels de côté 1/4.',
'Chaque patch est intégré exactement sur Q à partir de la déformation symétrique complète; rigidités de patch sommes de Gram positives.',
'Pour chaque patch: rang exact du bloc croisé 20x39, nombre de coefficients non nuls, norme de Frobenius exacte et rangs des blocs diagonaux.',
'La norme de Frobenius sert d’indicateur algébrique de couplage, pas de mesure d’énergie ni de transmission physique.',
'La dynamique est calculée en double précision pour les quatre patchs retenus par classement de norme; g={1,10}, eta={0.1,0.5,1}, cinq impulsions centrales.', '', 'SCAN EXACT:']
for r in scan: report.append(str(r))
report += ['', 'PATCHS RETENUS: '+', '.join(selected), 'DYNAMIQUE (min/moy/max des 5 canaux):']
for r in dyn_summary: report.append(str(r))
report += ['', 'LIMITES: modèle linéaire à 59 DDL; un seul plan de face scanné, symétries cubiques à exploiter avec prudence; aucun modèle de plaque/coque indépendant, non-linéarité, propagation continue ou calibration matérielle.']
(HERE/'RAPPORT_SPATIAL_V2_5.txt').write_text('\n'.join(report)+'\n')
files=[HERE/'audit_cube_spatial_scan_v2_5.py',HERE/'audit_cube_local_patches_v2_4.py',HERE/'audit_faces_cube_v2_2.py',HERE/'bases_cubiques_Eg_T2g_exactes.txt',HERE/'matrices_completes_Eg_T2g_exactes.txt',HERE/'Eg_K_aretes_distribue_gram.txt',HERE/'T2g_K_aretes_distribue_gram.txt',HERE/'SCAN_SPATIAL_EXACT_V2_5.csv',HERE/'TRANSFERT_SPATIAL_V2_5.csv',HERE/'SYNTHESE_DYNAMIQUE_V2_5.csv',HERE/'RAPPORT_SPATIAL_V2_5.txt']
sums=HERE/'SHA256SUMS_V2_5.txt';sums.write_text('\n'.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}' for p in files)+'\n');files.append(sums)
zp=HERE/'audit_cube_spatial_scan_v2_5.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.name)
with zipfile.ZipFile(zp) as z: bad=z.testzip()
if bad:raise RuntimeError(bad)
print('\n'.join(report));print('SCAN_COUNT',len(scan),'DYNAMIC_ROWS',len(rows),'ZIP_TEST',bad)
if os.environ.get('V25_SKIP_STANDALONE')!='1':
 with tempfile.TemporaryDirectory(prefix='v25_check_') as td:
  with zipfile.ZipFile(zp) as z:z.extractall(td)
  env={**os.environ,'V25_SKIP_STANDALONE':'1','V24_SKIP_STANDALONE':'1','V22_SKIP_STANDALONE':'1'}
  p=subprocess.run([sys.executable,str(Path(td)/'audit_cube_spatial_scan_v2_5.py')],cwd=td,capture_output=True,text=True,timeout=1200,env=env)
  print('STANDALONE_EXIT',p.returncode)
  if p.returncode:print(p.stdout);print(p.stderr);raise RuntimeError('standalone rerun failed')
