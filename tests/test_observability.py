from fastapi.testclient import TestClient
from app.main import app
c=TestClient(app)
def test_health_and_seed():d=c.get('/api/dashboard').json();assert c.get('/health').json()['lan_ready'] and d['summary']['metric_count']>=1
def test_threshold_creates_incident():r=c.post('/api/metrics',json={'service':'payments','metric':'error_rate','value':.8,'host':'node-b'});assert r.status_code==201;assert c.get('/api/dashboard').json()['summary']['open_incidents']>=1
def test_incident_transition():d=c.get('/api/dashboard').json();i=d['incidents'][0];assert c.patch(f"/api/incidents/{i['id']}",json={'status':'acknowledged','note':'On-call accepted'}).status_code==200
def test_invalid_metric_rejected():assert c.post('/api/metrics',json={'service':'','metric':'latency','value':1,'host':'x'}).status_code==422
def test_static_client():assert c.get('/').status_code==200
