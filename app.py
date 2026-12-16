from fastapi import FastAPI
app=FastAPI(title='c25-os25')
@app.get('/api/health')
def h(): return {'status':'ok','node':'c25-os25'}
