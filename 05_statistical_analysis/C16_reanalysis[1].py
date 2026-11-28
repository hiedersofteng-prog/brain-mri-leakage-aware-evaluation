import numpy as np, pandas as pd, hashlib, json, zipfile, io, itertools
from pathlib import Path
from scipy.stats import binomtest
ROOT=Path(__file__).resolve().parent
files={'CNN':'task_T_V4_FINAL_INTERNAL_TEST(1).zip','R50':'R50_T_V4_FINAL_INTERNAL_TEST(2).zip','DN121':'DN121_T_V4_FINAL_INTERNAL_TEST(2).zip'}
old=json.loads((ROOT/'dn121_final_three_model_analysis_bundle.json').read_text())
sha=lambda b: hashlib.sha256(b).hexdigest()
frames={}; audit={}; cms={}
classes=['glioma','meningioma','notumor','pituitary']
for m,f in files.items():
 p=ROOT/f
 with zipfile.ZipFile(p) as z:
  def read(s):
   ns=[n for n in z.namelist() if n.endswith('/'+s)]; assert len(ns)==1; return z.read(ns[0])
  man=pd.read_csv(io.BytesIO(read('archive_manifest.csv')))
  for row in man.itertuples():
   b=read(row.filename); assert len(b)==row.size_bytes and sha(b)==row.sha256,(m,row.filename)
  b=read('test_predictions.csv'); d=pd.read_csv(io.BytesIO(b)).set_index('filename').sort_index(); assert len(d)==1227 and d.index.is_unique
  assert np.array_equal(d.true_class.map(dict(zip(classes,range(4)))),d.true_label_index)
  assert np.array_equal(d.predicted_class.map(dict(zip(classes,range(4)))),d.predicted_label_index)
  assert np.array_equal(d.correct,d.true_label_index==d.predicted_label_index)
  assert np.array_equal(d[[f'prob_{c}' for c in classes]].values.argmax(1),d.predicted_label_index)
  cm=np.bincount(4*d.true_label_index+d.predicted_label_index,minlength=16).reshape(4,4); assert np.array_equal(cm,old['confusions'][m]); cms[m]=cm
  v=json.loads(read('source_model_verification.json')); assert v['verification']=='PASS'
  config=json.loads(read('experiment_config.json'))
  audit[m]={'archive':f,'archive_sha256':sha(p.read_bytes()),'manifest_entries_verified':len(man),'prediction_sha256':sha(b),'model_verification_record':v,'config':config,'confusion':cm.tolist()}; frames[m]=d
names=list(frames); base=frames[names[0]]; y=base.true_label_index.to_numpy(); n=len(y)
for d in frames.values(): assert d.index.equals(base.index) and np.array_equal(d.true_label_index,y)
assert np.bincount(y).tolist()==[356,334,185,352]
preds=np.stack([frames[m].predicted_label_index.to_numpy() for m in names]); correct=preds==y
# Macro F1 from confusion counts, fixed reference class support in every replicate.
def f1(cm):
 den=cm.sum(axis=-2)+cm.sum(axis=-1); return np.divide(2*np.diagonal(cm,axis1=-2,axis2=-1),den,out=np.zeros_like(den,dtype=float),where=den!=0).mean(axis=-1)
point=np.array([f1(cms[m]) for m in names]); assert np.allclose(point,[old['three_model_final'][m]['macro_f1'] for m in names],rtol=0,atol=1e-14)
seed=20261127; B=10000; rng=np.random.default_rng(seed); groups=[np.flatnonzero(y==c) for c in range(4)]
# One common resample for all models, stratified by reference class.
idx=np.concatenate([rng.choice(g,size=(B,len(g)),replace=True) for g in groups],axis=1)
assert idx.shape==(B,n)
vals=np.empty((B,3))
for j in range(3):
 codes=4*y[idx]+preds[j,idx]; cm=np.bincount((codes+16*np.arange(B)[:,None]).ravel(),minlength=16*B).reshape(B,4,4); vals[:,j]=f1(cm)
rows=[]
for i,j in itertools.combinations(range(3),2):
 a,b=names[i],names[j]; delta=vals[:,i]-vals[:,j]; lo,hi=np.percentile(delta,[2.5,97.5]); h=old['paired_bootstrap_deltas'][f'{b}_minus_{a}']; hlo,hhi=-h['macro_f1_ci95'][1],-h['macro_f1_ci95'][0]
 ao=int((correct[i]&~correct[j]).sum()); bo=int((correct[j]&~correct[i]).sum()); hp=next(x for x in old['pairwise_final'] if x['a']==a and x['b']==b); assert (ao,bo)==(hp['a_only'],hp['b_only'])
 rows.append(dict(comparison=f'{a} - {b}',observed_difference=point[i]-point[j],historical_bootstrap_mean=-h['macro_f1_mean'],historical_lower=hlo,historical_upper=hhi,new_bootstrap_mean=delta.mean(),new_lower=lo,new_upper=hi,a_only=ao,b_only=bo,archived_mcnemar_p=hp['p'],recomputed_exact_mcnemar_p=binomtest(ao,ao+bo,.5).pvalue))
res=pd.DataFrame(rows); res.to_csv(ROOT/'C16_paired_bootstrap_comparison.csv',index=False)
pd.DataFrame(vals,columns=names).to_csv(ROOT/'C16_bootstrap_replicates.csv',index=False)
(ROOT/'C16_bootstrap_audit.json').write_text(json.dumps({'method':'paired reference-class-stratified image-level nonparametric percentile bootstrap; common indices; replacement; fixed class counts','seed':seed,'rng':'NumPy default_rng PCG64','numpy':np.__version__,'replicates':B,'cohort_n':n,'class_counts':np.bincount(y).tolist(),'class_order':classes,'sources':audit,'aligned_filenames_sha256':sha('\n'.join(base.index).encode()),'historical_bundle_sha256':sha((ROOT/'dn121_final_three_model_analysis_bundle.json').read_bytes()),'results':rows},indent=2))
print(res.to_string(index=False)); print('manifest counts', {m:a['manifest_entries_verified'] for m,a in audit.items()})
