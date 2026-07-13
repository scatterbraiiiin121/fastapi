from fastapi_offline import FastAPIOffline

app= FastAPIOffline()

mylist= [10, 20, 30]

@app.get('/home/')
def home():
    return {'welcome': 'FASTAPIOFFLINE'}

@app.get('/getItems/')
def get_all():
    return {'Items': mylist}

@app.post('/addItem/{new_item}')
def add_item(new_item: int):
    mylist.append(new_item)
    return {'mylist after Insert': mylist}

@app.get('/lastItem')
def last_item():
    if len(mylist) > 0:
        return {'lastItem': mylist[-1]}
    else:
        return {'my list is empty'}
    
@app.delete('/removeItem/{del_item}')
def remove_item(del_item : int):
    if del_item in mylist:
        mylist.remove(del_item)
        return {f'{del_item} removed'}
    else:
        return {f'{del_item} not found'}
    
@app.delete('/popIndex/{index}')
def pop_by_index(index: int):
    if index < len(mylist):
        mylist.pop(index)
        return {f'{index} in mylist popped'}
    else:
        return {'index out of range'}
    
@app.put('/updateByItem/')
def update_item(old_item : int, new_item: int):
    if old_item in mylist:
        myindex = mylist.index(old_item)
        mylist[myindex] = new_item
        return {'New mylist': mylist}
    else:
        return {f'{old_item} Not Found'}

@app.put('/updateByIndex/')
def update_item(old_index : int, new_item: int):
    if old_index < len(mylist):
        mylist[old_index] = new_item
        return {'New mylist': mylist}
    else:
        return {f'{old_index} Not Found'}
