"""Periksa ulang tabel runtime dari log mentah, tanpa akses atau perintah robot."""
import csv,hashlib,json,math,statistics
from datetime import datetime,timedelta
from pathlib import Path
ROOT=Path.cwd();OUT=ROOT/'dokumentasi/2026-12-31/percobaan-46-pengganti-idle-supervised-seed42/analisis-pengganti-v2'
HASHES={'hyb42':'6cc425a2142fccb1ddc6be3d5fe070f27362c9fd3a71cc4e8dff346839e24c8a','hyb1337':'cd6bcb8bd9316930a14f4f1c5f6ee408e8dd64dddb52fb3c1e8773cde310b363','hyb2025':'68c4f20db711867e7bb508126638f09cbd482245887d835275d188ebd6e8afca','sup42':'c2d940ec3800dde0e311df310438eaba28b4013d7819ad958a79489c5b36568e','sup1337':'d41046c384c9795b7724db726a99abbbd26217ffa53c77412d5cfcf34a16e041','sup2025':'0157546d16279d48b8ca5e0ec147b771202353daeb6195eaab93cb8872098301'}

def percentile(vals,p):
 a=sorted(vals);q=(len(a)-1)*p;lo=math.floor(q);hi=math.ceil(q);return a[lo]+(a[hi]-a[lo])*(q-lo)

def main():
 manifest=json.loads((OUT/'manifest_log_mentah.json').read_text());issues=[]
 for name,digest in manifest.items():
  file=ROOT/name
  if not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest()!=digest:issues.append({'file':name,'issue':'hash'})
 with (OUT/'per_run.csv').open(newline='') as f:table=list(csv.DictReader(f))
 if len(table)!=36 or len({r['run_id'] for r in table})!=36 or len(manifest)!=108:issues.append({'issue':'jumlah_data'})
 for row in table:
  rid=row['run_id'];path=ROOT/'runs/op3_pytorch'/f'{rid}.csv'
  try:
   with path.open(newline='') as f:raw=list(csv.DictReader(f))
   meta=json.loads(path.with_suffix('.json').read_text());start=datetime.fromisoformat(row['window_start_utc']);end=datetime.fromisoformat(row['window_end_utc']);tw=datetime.fromisoformat(next(x['receive_time_utc'] for x in raw if x['is_warmup'].lower()=='false'))
   if end-start!=timedelta(seconds=60):raise ValueError('durasi_jendela')
   if row['condition']=='servo_idle' and start!=tw+timedelta(seconds=5):raise ValueError('jendela_idle')
   if row['condition'] not in ('servo_idle','walking_supported'):raise ValueError('kondisi')
   if meta['checkpoint_sha256']!=HASHES[row['checkpoint']]:raise ValueError('checkpoint')
   expected={'device':'cpu','precision':'FP32','imgsz':640,'confidence_threshold':.25,'iou_threshold':.45,'tracking_enabled':True,'tracker_config':'botsort.yaml','preview_enabled':True,'warmup_frames':30,'torch_num_threads_actual':4,'torch_interop_threads_actual':2,'condition':'servo_idle' if row['condition']=='servo_idle' else 'walking','status':'stopped','stop_reason':'duration_elapsed'}
   if any(meta.get(k)!=v for k,v in expected.items()):raise ValueError('konfigurasi')
   times=[datetime.fromisoformat(x['receive_time_utc']) for x in raw]
   if any(b<=a for a,b in zip(times,times[1:])) or times[-1]<end:raise ValueError('waktu_penerimaan')
   selected=[x for x in raw if start<=datetime.fromisoformat(x['receive_time_utc'])<=end]
   clean=[x for x in selected if not x['error']]
   if len(clean)<2 or any(x['is_warmup'].lower()!='false' or x['width']!='640' or x['height']!='480' for x in selected):raise ValueError('frame')
   stamps=[int(x['capture_stamp_ns']) for x in clean]
   if any(x<=0 for x in stamps) or any(b<=a for a,b in zip(stamps,stamps[1:])):raise ValueError('timestamp_kamera')
   if len(selected)-len(clean)>len(selected)*.01:raise ValueError('error_frame')
   lat=[float(x['end_to_end_ms']) for x in clean];cpu=[float(x['process_cpu_percent']) for x in clean];rss=[float(x['process_rss_bytes'])/1048576 for x in clean]
   if not all(math.isfinite(v) for v in lat+cpu+rss):raise ValueError('nilai_nonfinite')
   result={'frames':len(selected),'latency_mean_ms':statistics.mean(lat),'latency_median_ms':statistics.median(lat),'latency_p95_ms':percentile(lat,.95),'fps':(len(stamps)-1)*1e9/(stamps[-1]-stamps[0]),'cpu_percent_one_core':statistics.mean(cpu),'cpu_percent_16_cores':statistics.mean(cpu)/16,'rss_mib':statistics.mean(rss)}
   for key,value in result.items():
    if abs(float(row[key])-value)>1e-6:issues.append({'run_id':rid,'metric':key,'issue':'nilai_tidak_sama'})
  except Exception as exc:issues.append({'run_id':rid,'issue':f'{type(exc).__name__}: {exc}'})
 print(json.dumps({'runs':len(table),'files':len(manifest),'tolerance':1e-6,'issues':issues},indent=2,ensure_ascii=False));return int(bool(issues))
if __name__=='__main__':raise SystemExit(main())
