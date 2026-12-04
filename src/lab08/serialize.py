import json
from src.lab08.models import student_to_dict,make_student,student_from_dict,validate_student
from src.lab05.csv_to_json import csv_to_json
from pathlib import Path
from datetime import date
import os

def error_check(rec):
    if len(rec)!=4:
        return "Невернаый формат"
    if list(dict.keys(rec))!=['fio', 'birthdate', 'group', 'gpa']:
        return "Неверные ключи"
    fio=list(dict.values(rec))[0]
    birthdate=list(dict.values(rec))[1]
    group=list(dict.values(rec))[2]
    gpa=list(dict.values(rec))[3]
    if len(fio)==0:
        return "Пустое имя"
    if len(group)==0:
        return "Пустая группа"
    if len(birthdate)==0:
        return "Пустая дата"
    if not 0<=gpa<=5:
        return "Неверная оценка"
    try:
        date.fromisoformat(birthdate)
    except ValueError:
        return "Неверная дата"
    else:
        return ""

def students_to_json(students, path):
    data=[]
    for s in range(len(students)):
        try:
            data.append(student_to_dict(students[s]))
        except ValueError:
            path="data/lab08/students_bad.json"
            print(f"Ошибка в записи номер {s+1}: {error_check(students[s])}")
    with Path(path).open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def students_from_json(path):
    with open(Path(path),"r",encoding="utf-8") as f:
        p=json.load(f)
    for i in range(len(p)):
        try:
            print(student_from_dict(p[i]))
        except ValueError:
            raise ValueError(f"Ошибка в записи номер {i+1}, причину см. выше")

def update_student(original, fio: str | None = None,
                    birthdate: str | None = None,
                    group: str | None = None,
                    gpa: int | float | None = None):
    rec=student_to_dict(original)
    validate_student(rec)
    keys=list(dict.keys(rec))
    if fio:
        rec[keys[0]]=fio
    if birthdate:
        rec[keys[1]]=birthdate
    if group:
        rec[keys[2]]=group
    if gpa:
        rec[keys[3]]=gpa
    validate_student(rec)
    return rec

def student_from_csv(path_csv):
    csv_to_json(path_csv,"data/lab08/students_from_csv.json")
    with open(Path("data/lab08/students_from_csv.json"),"r",encoding="utf-8") as f:
        p=json.load(f)
    for k in p:
        keys=list(dict.keys(k))
        old_data=list(dict.values(k))
        k[keys[3]]=float(old_data[3])
    os.remove("data/lab08/students_from_csv.json")
    for x in p:
        validate_student(x)
    return p

'''
students_to_json([{'fio': 'Студент Номер Один', 'birthdate': '2007-06-07', 'group': 'БИВТ-26-6-5', 'gpa': 4.2},\
                  {'fio': 'Студент Номер Два', 'birthdate': '2007-12-16', 'group': 'БИВТ-26-6-5', 'gpa': 4.8},\
                  {'fio': 'Студент Номер Три', 'birthdate': '2007-10-22', 'group': 'БИВТ-26-6-5', 'gpa': 4.4}],\
                 "data/lab08/students_output.json")
print("students_from_json")
students_from_json("data/lab08/students_input.json")
print(update_student({'fio': 'Студент Номер Один', 'birthdate': '2007-06-07', 'group': 'БИВТ-26-6-5', 'gpa': 4.2},\
                     fio="Иванов Иван Иванович", gpa=3.8))
print(student_from_csv("data/lab08/student_csv.csv"))
'''
#     python -m src.lab08.serialize