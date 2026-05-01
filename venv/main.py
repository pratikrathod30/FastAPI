from fastapi import FastAPI
 
app = FastAPI()

@app.get('/')
def index():
    return {'data':{'Name' : 'Pratik'}}

@app.get('/about')
def about():
    return "This is About Page"
    