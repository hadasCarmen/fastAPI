from fastapi import FastAPI
from fastAPI.string_ops import (
 reverse_str, to_upper, remove_vowels,
 remove_every_third, letter_counts_map
)
import json


l1=[{"name":"hadas","id":1}]

app = FastAPI()
@app.get("/")
def get_user():
    return {"name":"elazar","age":22}


@app.get('/id/{id}')
def get_id(id):
    return [user for user in l1 if user["id"]==int(id)][0]["name"]

@app.get('/reverse')
def reverse_string(s):
    return reverse_str(s)



@app.get('/uppercase/{text}')
def  to_upperi(text):
    return  to_upper(text)

@app.post('/remove-vowels')
def remove_vowelss(body:dict):
    return remove_vowels(body["text"])


@app.post('/remove-every-third')
def remove_every_third1(body:dict):
    devider=remove_every_third(body["text"])
    return {"original":devider[0],"result":''.join(devider[2])}


@app.post('//letter-counts')
def letter_counts_map1(body:dict):
    dict1=letter_counts_map(body["text"])
    with open("data/letter_counts.json",'w') as f:
        json.dump(dict1,f)
    return {"original":body["text"],"counts":dict1,"saved_to": "data/letter_counts.json"}















# file_path = "data/letter_counts.json"
# with open(file_path, "w", encoding="utf-8") as f:
#     json.dump(counts, f, ensure_ascii=False, indent=4)
# # החזרת התוצאה
# return {
#         "original": text,
#         "counts": counts,
#         "saved_to": file_path
#     }