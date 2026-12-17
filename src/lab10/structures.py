from collections import deque
class stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if len(self._data)!=0:
            return self._data.pop()
        else:
            raise IndexError("Пустой стек")

    def peek(self):
        if len(self._data)!=0:
            return self._data[-1]
        else:
            return None

    def is_empty(self):
        try:
            self._data[-1]
        except IndexError:
            return True
        else:
            return False
   
    def __str__(self):
        return f"stack{self._data}"

class queue:
    def __init__(self):
        # ошибка: вместо deque используется list → операции O(n)
        self._data=deque()

    def enqueue(self, item):
        # ошибка: вставка в начало, а не в конец
        self._data.append(item)

    def dequeue(self):
        try:
            self._data.popleft()
        except IndexError:
            raise IndexError("Очередь пуста")

    def peek(self):
        if len(self._data)!=0:
            return self._data[0]
        else:
            return None

    def is_empty(self):
        return not self._data

    def __str__(self):
        return f"{self._data}"

def is_balanced(s: str):
    st=stack()
    f=0
    count1=0 #()
    count2=0 #[]
    count3=0 #{}
    for i in s:
        if i in ("(",")","[","]","{","}") and st.is_empty()==True:
            if i=="(":
                count1+=1
            if i=="[":
                count2+=1
            if i=="{":
                count3+=1
            st.push(i)
        elif i in ("(",")","[","]","{","}") and st.is_empty()==False:
            if i=="(" and st.peek()!="(":
                count1+=1
                st.push(i)
            elif i=="[" and st.peek()!="[":
                count2+=1
                st.push(i)
            elif i=="{" and st.peek()!="{":
                count3+=1
                st.push(i)
            elif i==")" and st.peek() not in (")","[","{"):
                count1-=1
                st.push(i)
            elif i=="]" and st.peek() not in ("]","(","{"):
                count2-=1
                st.push(i)
            elif i=="}" and st.peek() not in ("}","[","("):
                count3-=1
                st.push(i)
            else:
                f+=1

    if count1==count2==count3==0 and f==0:
        return True
    else:
        return False

d=""
c="(kdl{dele,eodod},[wdmwd,wldk])"
b="[wkdnwkd,(wkdnwmdkw),{kwdmwldw,a},[odwmwld,qodm],(wldmwl)]"
a="(dkmwkdnw[skdnnwks,qodjwodm,{wkd{wkdmql,ddosdm}nwwmk}]),[wkdmnwjkm[wdnidkldd,{wdn,[dnwkmd],ksqq}]]"
t=1
if t!=0:
    print(a)
    print(is_balanced(a))
    print(b)
    print(is_balanced(b))
    print(c)
    print(is_balanced(c))
    print([],d)
    print(is_balanced(d))
    st=stack()
    st.push(1)
    st.push(2)
    st.push(3)
    q=queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print(st)
    print("")
    print(q)
#     python -m src.lab10.structures