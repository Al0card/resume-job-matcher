import json
with open("data/skills.json") as file:
    content = file.read()
    
dicto = json.loads(content)

text = " i am a data engineer familiar with sql, spark, bigquery, kafka, aws"
for key, value in dicto.items():
    for v in value:
        if v.lower() in text:
            print("category : ", key, "skill : ", v)

