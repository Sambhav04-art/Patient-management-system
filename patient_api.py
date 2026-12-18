from fastapi import FastAPI , Path , HTTPException , Query
import json

app = FastAPI()

def load_data():
    with open('patients.json' , 'r') as f:
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return {'message' : 'Patient management system'}

@app.get("/about")
def about():
    return {'message' : 'Fully functional API to manage your patients records.'}


@app.get("/view")
def view():
    data = load_data()
    return data

@app.get('/patients/{patients_id}')
def view_patients(patients_id : str = Path(... , description='ID of the patient' , example='P001')):

    data = load_data()

    if patients_id in data:
        return data[patients_id]
    raise HTTPException(status_code='404' , detail='Patient Not Found')

@app.get('/sort')
def sort_patients(sort_by: str = Query(... , description='Sort on basis of height , weight or bmi') , order: str = Query('asc' , description='Sort in asc or dsc order')):

    valid_fields = ['height' , 'weight' , 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code='404' , detail=f'Invalid field select from {valid_fields}')

    if order not in ['asc' , 'dsc']:
        raise HTTPException(status_code='404' , detail='Invalid order select from {asc/dsc}')

    data = load_data

    sort_order = True if order == 'dsc' else False

    sorted_data = sorted( data.values() , key=lambda x:x.get(sort_by,0) , reverse=sort_order)
    
    return sorted_data





