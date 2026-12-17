class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class SinglyLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self._size=0

    def ll_from_list(self, values):
        if values:
            for i in values:
                self.append(i)
            return self
        else:
            return None

    def ll_to_list(self):
        if self:
            return(list(self))
        else:
            return None

    def append(self, value):
        new_node=Node(value)
        if self.head is None:
            self.head=self.tail=new_node
        else:
            self.tail.next=new_node
            self.tail=new_node
        self._size+=1

    def prepend(self, value):
        new_node=Node(value, next=self.head)
        self.head=new_node
        if self.tail is None:
            self.tail=new_node
        self._size+=1
        return self.head

    def insert(self, idx, value):
        if idx<0 or idx>self._size:
            raise IndexError("Некорректный индекс")

        if idx==0:
            self.prepend(value)
            return

        if idx==self._size:
            self.append(value)
            return

        current=self.head
        for _ in range(idx-1):
            current=current.next

        new_node=Node(value, next=current.next) #цепляем все от idx до конца
        current.next=new_node #цепляем все от головы до idx
        self._size+=1

    def ll_remove_at(self, idx: int):
        current=self.head
        for _ in range(idx-1):
            current=current.next
        target=current.next
        current.next=target.next 
        self._size-=1

    def ll_reverse(self):
        prev=None
        cur=self.head
        self.tail=self.head  # старая голова станет новым хвостом

        while cur is not None:
            nxt=cur.next  # запоминаем следующий узел
            cur.next=prev       # разворачиваем стрелку назад
            prev=cur            # сдвигаем prev вперёд
            cur=nxt       # переходим к следующему узлу

        self.head=prev  # последний обработанный узел становится новой головой

    def __iter__(self):
        current=self.head
        while current is not None:
            yield current.value
            current=current.next

    def __len__(self):
        return self._size

    def __repr__(self):
        values=list(self)
        a=''
        for i in values:
            a+=f"[{i}] -> "
        a+="None"
        return a

t=1
if t!=0:
    ll=SinglyLinkedList()
    ll=ll.ll_from_list([1,2,3,4,5])
    print(ll)
    print("")
    ll.prepend(6)
    print("prepend")
    print(ll)
    print("")
    ll.append(7)
    print("append")
    print(ll)
    print("")
    ll.insert(3,10)
    print("insert")
    print(ll)
    print("")
    ll.ll_remove_at(4)
    print("remove")
    print(ll)
    print("")
    ll.ll_reverse()
    print("reverse")
    print(ll)
#       python -m src.lab10.linked_list