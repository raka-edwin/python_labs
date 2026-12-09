from pathlib import Path
import csv
import json
from src.lab08.models import student_to_dict,make_student,student_from_dict,validate_student
from src.lib.text import normalize,tokenize,count_freq,top_n
#from src.lab08.serialize import update_student

file="data/lab09/students.csv"
students={'fio': 'Студент Номер Один', 'birthdate': '2007-06-07', 'group': 'БИВТ-26-6-5', 'gpa': 4.2},\
    {'fio': 'Студент Номер Два', 'birthdate': '2007-12-16', 'group': 'БИВТ-26-6-5', 'gpa': 4.8},\
    {'fio': 'Студент Номер Три', 'birthdate': '2007-10-22', 'group': 'БИВТ-26-6-5', 'gpa': 4.4}
student={'fio': 'Студент Номер Четыре', 'birthdate': '2007-08-13', 'group': 'БИВТ-26-6-5', 'gpa': 4.1}

def update_student1(original,
                    fio: str | None = None,
                    birthdate: str | None = None,
                    group: str | None = None,
                    gpa: int | float | None = None):
    rec=student_to_dict(original)
    validate_student(rec)
    keys=list(dict.keys(rec))
    if fio is not None:
        rec[keys[0]]=fio
    if birthdate is not None:
        rec[keys[1]]=birthdate
    if group:
        rec[keys[2]]=group
    if gpa:
        rec[keys[3]]=gpa
    validate_student(rec)
    return rec

def ensure_storage(path):
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fio","birthdate","group","gpa"])

def load_students(path):
    l=[]
    l1=[]
    with open(Path(path),"r", encoding="utf-8") as f:
        r=csv.reader(f)
        for k in r:
            l.append(k)
    if l[0]!=["fio","birthdate","group","gpa"]:
        raise ValueError
    for i in range(1,len(l)):
        l1.append(make_student(l[i][0],l[i][1],l[i][2],float(l[i][3])))
    return l1

def save_students(path, students):
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fio","birthdate","group","gpa"])
        for k in students:
            w.writerow(student_from_dict(k))

def add_student(path, student):
    k=load_students(path)
    validate_student(student)
    k.append(student)
    save_students(path,k)

def list_students(path, sort_by):
    k=load_students(path)
    save_students(path, sorted(k, key=lambda k: k[sort_by]))
    return load_students(path)
    
def find_students(path, substr):
    rows=load_students(path)
    k=[]
    for i in rows:
        if normalize(i["fio"])==normalize(substr):
            k.append(i)
    return k

def remove_student(path, fio):
    k=0
    rows=load_students(path)
    for i, r in enumerate(rows):
        if normalize(r["fio"])==normalize(fio):
            k+=1
            rows.pop(i)
            break
    save_students(path, rows)
    return k

def update_student(path, fio, birthdate: str | None = None,
                   group: str | None = None,
                   gpa: int | float | None = None):
    rows=load_students(path)
    k=0
    birthdate1=birthdate
    group1=group
    gpa1=gpa
    for r in range(len(rows)):
        if normalize(rows[r]["fio"])==normalize(fio) and k==0:
            k+=1
            rows[r]=update_student1(rows[r], birthdate=birthdate1, group=group1, gpa=gpa1)
    save_students(path, rows)
    return k!=0

def stats(path,f: int | None=None):
    k=load_students(path)
    stats={"count": "", "min_gpa": "","max_gpa": "","avg_gpa": "", "groups":\
            {"БИВТ-26-6-1": "", "БИВТ-26-6-2": "", "БИВТ-26-6-3": ""}, "top_5_students": []}
    stats["count"]=len(k)
    stats["min_gpa"]=min(h["gpa"] for h in k)
    stats["max_gpa"]=max(h["gpa"] for h in k)
    stats["avg_gpa"]=sum(h["gpa"] for h in k)/len(k)
    stats["groups"]["БИВТ-26-6-1"]=len([k[i] for i in range(len(k)) if k[i]["group"]=="БИВТ-26-6-1"])
    stats["groups"]["БИВТ-26-6-2"]=len([k[i] for i in range(len(k)) if k[i]["group"]=="БИВТ-26-6-2"])
    stats["groups"]["БИВТ-26-6-3"]=len([k[i] for i in range(len(k)) if k[i]["group"]=="БИВТ-26-6-3"])
    stats["top_5_students"]=sorted(k, key=lambda k: k["gpa"], reverse=True)[:5]
    #если нужно создать файл со статистикой, можно дописать в функцию любое число f
    if f:
        with Path("data/lab09/stats.json").open("w", encoding="utf-8") as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
    return stats

m=0
if m!=0:
    print("load_students")
    print(load_students(file))
    print("")
    print("list_student")
    print(list_students(file, "gpa"))
    print("")
    print("find_students")
    print(find_students(file, "Студент номЕр двА"))
    print("")
    print("remove_student")
    print(remove_student(file, "Студент номЕр двА"))
    print("")
    print("update_student")
    print(update_student(file, "Студент Номер Один", gpa=3.8))
#     python -m src.lab09.group