from datetime import date
from src.lib.text import normalize,tokenize

def make_student(fio, birthdate, group, gpa):
    info=[]
    if len(fio)!=0:
        info.append(fio)
    else:
        raise ValueError("Пустое имя")
    if date.fromisoformat(birthdate) and len(birthdate)!=0:
        info.append(birthdate)
    elif len(birthdate)==0:
        raise ValueError("Пустая дата")
    else:
        raise ValueError("Неверная дата")
    if len(group)!=0:
            info.append(group)
    else:
        raise ValueError("Пустая группа")
    if 0<=gpa<=5:
            info.append(float(gpa))
    else:
        raise ValueError("Неверная оценка")
    return {"fio": info[0], "birthdate": info[1], "group": info[2], "gpa": info[3]}

def validate_student(rec):
    if len(rec)!=4:
         raise ValueError("Неверный формат")
    if list(dict.keys(rec))!=['fio', 'birthdate', 'group', 'gpa']:
         raise ValueError("Неверные ключи")
    fio=list(dict.values(rec))[0]
    birthdate=list(dict.values(rec))[1]
    group=list(dict.values(rec))[2]
    gpa=list(dict.values(rec))[3]
    if not make_student(fio,birthdate,group,gpa):
         raise ValueError

def student_age(rec):
    validate_student(rec)
    birthdate=list(dict.values(rec))[1]
    birth=(birthdate.split("-"))
    today=str(date.today()).split("-")
    a0=int(birth[0])
    a1=int(birth[1])
    a2=int(birth[2])
    b0=int(today[0])
    b1=int(today[1])
    b2=int(today[2])
    if b1>a1:
         return b0-a0
    if b1==a1:
         if b2>=a2:
              return b0-a0
         else:
              return b0-a0-1
    if b1<a1:
         return b0-a0-1

def format_student(rec):
     validate_student(rec)
     name=str(list(dict.values(rec))[0])
     group=str(list(dict.values(rec))[2])
     gpa=str(list(dict.values(rec))[3])
     b=tokenize(normalize(name))
     return (b[0][0].upper()+b[0][1:]+" "+b[1][0].upper()+"."+b[2][0].upper()+". "+"("+group+")"+(", ")+str(student_age(rec))+" лет, "+"GPA "+gpa)
     
def student_to_dict(rec):
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": rec["gpa"],
    }

def student_from_dict(d):
     validate_student(d)
     return [d["fio"],d["birthdate"],d["group"],float(d["gpa"])]

k=0
if k!=0:
    print("make_student")
    print(make_student('Студент Номер Один','2007-06-07','БИВТ-26-6-5',4.2))
    print("")
    print("validate_student")
    print(validate_student(make_student('Студент Номер Один','2007-06-07','БИВТ-26-6-5',4.2)))
    print("")
    print("student_age")
    print(student_age(make_student('Студент Номер Один','2007-06-07','БИВТ-26-6-5',4.2)))
    print("")
    print("format_student")
    print(format_student(make_student('Студент Номер Один','2007-06-07','БИВТ-26-6-5',4.2)))
    print("")
    print("student_to_dict (создание копии)")
    print(student_to_dict(make_student('Студент Номер Один','2007-06-07','БИВТ-26-6-5',4.2)))
    print("")
    print("student_from_dict")
    print(student_from_dict(student_to_dict(make_student('Студент Номер Один','2007-06-07','БИВТ-26-6-5',4.2))))
#     python -m src.lab08.models