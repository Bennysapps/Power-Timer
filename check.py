from unittest.mock import patch
from pathlib import Path
import tempfile, datetime as dt, json, runpy, os, time
os.environ['TZ']='Europe/London'
time.tzset()
g=runpy.run_path('unpack/usr/bin/power-timer',run_name='timer')
globals().update({k:v for k,v in g.items() if not k.startswith('_')})
def ts(s): return dt.datetime.fromisoformat(s).timestamp()
now=ts('2026-12-25 21:00')
day=dt.date(2026,12,25)
assert scheduled(0,day,22,5,0,now)['due']==ts('2026-12-25 22:05')
for r,expected in enumerate(['','2026-12-26','2026-12-28','2027-01-01']):
 if r: assert scheduled(1,day,20,5,r,now)['due']==ts(expected+' 20:05')
for call in [lambda:scheduled(0,day,20,5,0,now),lambda:countdown(1,0,now),lambda:stamp(dt.date(2027,3,28),1,30)]:
 try:call()
 except ValueError:continue
 raise AssertionError
assert next_run(scheduled(1,dt.date(2027,3,27),1,30,1,now),ts('2027-03-27 01:30'))['due']==ts('2027-03-29 01:30')
assert remaining(3661)==('01:01:01','1h 01m')
class Dummy:
 tick=Timer.tick
 cancel=Timer.cancel
 stop_job=Timer.stop_job
 activate_job=Timer.activate_job
 refresh=Timer.refresh
 display=Timer.display
 job=win=tray=None
 count=0
 def hold(self): self.count+=1
 def release(self): self.count-=1
 def notify(self,*args):self.notes.append(args)
 def withdraw_notification(self,*args):pass
with tempfile.TemporaryDirectory() as folder,patch('subprocess.Popen',side_effect=OSError),patch('subprocess.run') as run,patch('time.time',return_value=now) as clock:
 save.__globals__['FILE']=Path(folder)/'test.json'
 for action in [0,1,2,'cancel','missed']:
    d=Dummy()
    d.notes=[]
    job=countdown(action if isinstance(action,int) else 0,5,now)
    clock.return_value=now
    save(job)
    d.activate_job(json.loads(save.__globals__['FILE'].read_text()))
    d.tick()
    d.tick()
    assert len(d.notes)==1 and d.count==1
    if action=='cancel':d.cancel()
    else:
        if action!='missed':
            for i in range(1,300):
                clock.return_value=now+i
                d.tick()
        clock.return_value=now+300
        d.tick()
    assert d.job is None and d.count==0 and save.__globals__['FILE'].read_text()=='null'
    if action in (0,1):run.assert_called_once_with(['/usr/bin/systemctl','--no-ask-password',['poweroff','reboot'][action]],check=True,timeout=20)
    else:run.assert_not_called()
    run.reset_mock()
 clock.return_value=now
 d.activate_job(scheduled(2,day,21,1,1,now))
 for i in range(61):
    clock.return_value=now+i
    d.tick()
 assert d.job['due']==ts('2026-12-26 21:01') and d.count==1
 d.cancel()
print('All timer checks passed')
