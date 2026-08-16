from fastapi import FastAPI,HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel,Field
from .store import ObservabilityStore
app=FastAPI(title='Network Observability Incident Platform');store=ObservabilityStore()
class Metric(BaseModel):service:str;metric:str;value:float;host:str
class Transition(BaseModel):status:str;note:str=Field(min_length=2)
@app.get('/health')
def health():return {'status':'ok','service':'network-observability-incident-platform','lan_ready':True}
@app.get('/api/dashboard')
def dashboard():return store.dashboard()
@app.post('/api/metrics',status_code=201)
def metrics(p:Metric):
 try:return store.ingest(p.model_dump())
 except ValueError as e:raise HTTPException(422,str(e))
@app.patch('/api/incidents/{incident_id}')
def incidents(incident_id:int,p:Transition):
 try:return store.transition(incident_id,p.status,p.note)
 except ValueError as e:raise HTTPException(422,str(e))
app.mount('/',StaticFiles(directory='public',html=True),name='public')
