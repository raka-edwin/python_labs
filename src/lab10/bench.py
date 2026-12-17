import timeit
from collections import deque
import random
from src.lab10.linked_list import SinglyLinkedList
from src.lab04.io_txt_csv import write_csv

def bench_queue(n):
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_queue = timeit.timeit(lambda: dq.popleft(), number=n)
    return(["pop",n,"list",f"{round(t_list,3)}c","queue",f"{round(t_queue,3)}c",f"{round(t_list/t_queue,2)}x"])

def bench_ll(n):
    x=[]
    for _ in range(n):
        x.append(random.randint(-100,100))
    y=[]
    ll=SinglyLinkedList()
    t_list = timeit.timeit(lambda: y.insert(0,6), number=n)
    t_sll = timeit.timeit(lambda: ll.prepend(x), number=n)
    return(["insert",n,"list",f"{round(t_list,3)}c","sll",f"{round(t_sll,3)}c",f"{round(t_list/t_sll,2)}x"])

a1=bench_queue(10000)
a2=bench_queue(100000)
a3=bench_ll(10000)
a4=bench_ll(100000)
print("pop")
print(f"{a1[0]}, {a1[1]}, {a1[2]}: {a1[3]}, {a1[4]}: {a1[5]}, {a1[6]}")
print(f"{a2[0]}, {a2[1]}, {a2[2]}: {a2[3]}, {a2[4]}: {a2[5]}, {a2[6]}")
print("insert")
print(f"{a3[0]}, {a3[1]}, {a3[2]}: {a3[3]}, {a3[4]}: {a3[5]}, {a3[6]}")
print(f"{a4[0]}, {a4[1]}, {a4[2]}: {a4[3]}, {a4[4]}: {a4[5]}, {a4[6]}")
write_csv([["pop"],a1,a2,["insert"],a3,a4],"data/lab10/bench.csv")
#      python -m src.lab10.bench