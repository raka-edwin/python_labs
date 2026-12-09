import argparse
from src.lab09.group import save_students,add_student,list_students,find_students,load_students,remove_student,update_student,stats
from src.lab08.models import student_to_dict,make_student,student_from_dict,validate_student,format_student
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Управление данными")
    sub = parser.add_subparsers(dest="cmd")

    p1 = sub.add_parser("add", help="Добавить студента")
    p1.add_argument("--db", dest="path", type=Path, default="data/lab09/students.csv", required=False)
    p1.add_argument("--fio", dest="fio", required=True)
    p1.add_argument("--birthdate", dest="birthdate", required=True)
    p1.add_argument("--group", dest="group", required=True)
    p1.add_argument("--gpa", dest="gpa", required=True)

    p2 = sub.add_parser("list", help="Сортировка студентов")
    p2.add_argument("--db", dest="path", type=Path, default="data/lab09/students.csv", required=False)
    p2.add_argument("--sort", dest="sort", type=str, required=True)

    p3 = sub.add_parser("find", help="Найти студента")
    p3.add_argument("--db", dest="path", type=Path, default="data/lab09/students.csv", required=False)
    p3.add_argument("--q", dest="student", type=str, required=True)

    p4 = sub.add_parser("remove", help="Удалить студента")
    p4.add_argument("--db", dest="path", type=Path, default="data/lab09/students.csv", required=False)
    p4.add_argument("--fio", dest="fio", type=str, required=True)

    p5 = sub.add_parser("update", help="Обновить студента")
    p5.add_argument("--db", dest="path", type=Path, default="data/lab09/students.csv", required=False)
    p5.add_argument("--fio", dest="fio", type=str, required=True)
    p5.add_argument("--birthdate", dest="birthdate", type=str, required=False)
    p5.add_argument("--group", dest="group", type=str, required=False)
    p5.add_argument("--gpa", dest="gpa", required=False)

    p6 = sub.add_parser("format", help="Вывод всех записей")
    p6.add_argument("--db", dest="path", type=Path, default="data/lab09/students.csv", required=False)

    p7 = sub.add_parser("stats", help="Статистика по студентам")
    p7.add_argument("--db", dest="path", type=Path, default="data/lab09/students.csv", required=False)
    p7.add_argument("--f", dest="check", type=int, required=False)

    args = parser.parse_args()

    if args.cmd == "add":
        if args.fio and args.birthdate and args.group and args.gpa and args.path:
            add_student(args.path, make_student(args.fio, args.birthdate, args.group, float(args.gpa)))
        else:
            raise FileNotFoundError

    if args.cmd == "list":
        if args.path and args.sort:
            list_students(args.path, args.sort)
        else:
            raise FileNotFoundError

    if args.cmd == "find":
        if args.path and args.student:
            print(find_students(args.path, args.student))
        else:
            raise FileNotFoundError

    if args.cmd == "remove":
        if args.path and args.fio:
            print(remove_student(args.path, args.fio))
        else:
            raise FileNotFoundError

    if args.cmd == "update":
        if args.path and args.fio and (args.birthdate or args.group or args.gpa):
            update_student(args.path, args.fio, args.birthdate, args.group, args.gpa)
        else:
            raise FileNotFoundError

    if args.cmd == "format":
        if args.path:
            for k in load_students(args.path):
                print(format_student(k))
        else:
            raise FileNotFoundError

    if args.cmd == "stats":
        if args.path and args.check:
            print(stats(args.path,1))
        elif args.path and type(args.check)!=int:
            print(stats(args.path))
        else:
            raise FileNotFoundError

main()
#  python -m src.lab09.cli_students add --fio "ОНк ЛОВР ДЖжж" --birthdate "2007-01-10" --group "kwddnedi" --gpa 3
#  python -m src.lab09.cli_students list --sort "fio"
#  python -m src.lab09.cli_students find --q "Студент Номер Два"
#  python -m src.lab09.cli_students remove --fio "Студент Номер Два"
#  python -m src.lab09.cli_students update --fio "Студент Номер Два" --group "NXOEJB"
#  python -m src.lab09.cli_students format
#  python -m src.lab09.cli_students stats