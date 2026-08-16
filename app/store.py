import sqlite3,json
from pathlib import Path
from datetime import datetime,timezone
def now():return datetime.now(timezone.utc).isoformat()
class ObservabilityStore:
 def __init__(self,path='data/observability.sqlite'):
  if path!=':memory:':Path(path).parent.mkdir(parents=True,exist_ok=True)
  self.db=sqlite3.connect(path,check_same_thread=False);self.db.row_factory=sqlite3.Row;self.db.execute('PRAGMA journal_mode=WAL');self.db.executescript("""CREATE TABLE IF NOT EXISTS metric_events(id INTEGER PRIMARY KEY,service TEXT,metric TEXT,value REAL,host TEXT,created_at TEXT);CREATE TABLE IF NOT EXISTS incidents(id INTEGER PRIMARY KEY,service TEXT,severity TEXT,status TEXT,summary TEXT,metric_event_id INTEGER,created_at TEXT);CREATE TABLE IF NOT EXISTS incident_events(id INTEGER PRIMARY KEY,incident_id INTEGER,status TEXT,note TEXT,created_at TEXT);CREATE TABLE IF NOT EXISTS audit_events(id INTEGER PRIMARY KEY,action TEXT,entity_type TEXT,entity_id INTEGER,metadata TEXT,created_at TEXT);""");self.db.commit();self.seed()
 def seed(self):
  if self.db.execute('SELECT 1 FROM metric_events').fetchone():return
  self.ingest({'service':'checkout','metric':'error_rate','value':0.03,'host':'node-a'},actor='system')
 def ingest(self,event,actor='operator'):
  for k in ('service','metric','host'):
   if not str(event.get(k,'')).strip():raise ValueError(f'{k} is required')
  value=float(event.get('value'))
  cur=self.db.execute('INSERT INTO metric_events(service,metric,value,host,created_at) VALUES (?,?,?,?,?)',(event['service'],event['metric'],value,event['host'],now()));eid=cur.lastrowid
  if value>=.5 and event['metric']=='error_rate':
   inc=self.db.execute('INSERT INTO incidents(service,severity,status,summary,metric_event_id,created_at) VALUES (?,?,?,?,?,?)',(event['service'],'critical','open','Error rate threshold exceeded',eid,now())).lastrowid;self.db.execute('INSERT INTO incident_events(incident_id,status,note,created_at) VALUES (?,?,?,?)',(inc,'open','Created by threshold rule',now()))
  self.db.execute('INSERT INTO audit_events(action,entity_type,entity_id,metadata,created_at) VALUES (?,?,?,?,?)',('metric.ingested','metric_event',eid,json.dumps({'actor':actor}),now()));self.db.commit();return {'event_id':eid}
 def dashboard(self):return {'metrics':[dict(r) for r in self.db.execute('SELECT * FROM metric_events ORDER BY id DESC LIMIT 100')],'incidents':[dict(r) for r in self.db.execute('SELECT * FROM incidents ORDER BY id DESC')],'audit':[dict(r) for r in self.db.execute('SELECT * FROM audit_events ORDER BY id DESC LIMIT 50')],'summary':dict(self.db.execute("SELECT COUNT(*) metric_count,(SELECT COUNT(*) FROM incidents WHERE status='open') open_incidents FROM metric_events").fetchone())}
 def transition(self,incident_id,status,note):
  if status not in {'acknowledged','resolved'}:raise ValueError('invalid incident status')
  if not self.db.execute('SELECT id FROM incidents WHERE id=?',(incident_id,)).fetchone():raise ValueError('incident not found')
  self.db.execute('UPDATE incidents SET status=? WHERE id=?',(status,incident_id));self.db.execute('INSERT INTO incident_events(incident_id,status,note,created_at) VALUES (?,?,?,?)',(incident_id,status,note,now()));self.db.commit();return {'id':incident_id,'status':status}
