import json

class DataDumpJson:
 def __call__(self,*,data_raw: dict) -> None:
    data =  json.dumps(data_raw,indent=8)
    with open("./data.json","w") as f:
        f.write(data)



