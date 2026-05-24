import json
with open("data/skills.json") as file:
    content = file.read()


def extract_skills(text):
    dicto = json.loads(content)
    extracted_skills = {}
    for key, value in dicto.items():
        for v in value:
            if v.lower() in text:
                if key in extracted_skills:
                    listo = extracted_skills[key]
                    listo.append(v)
                    extracted_skills[key] = listo
                else:
                    extracted_skills[key] = [v]
    return extracted_skills




