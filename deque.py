Select (Select count(*) from tran where id>261101000000000000 and id<261130000000000000 and lifephase!='Presentment' and kind!='ExportObj')
- (Select count(*) from tran where id>261101000000000000 and id<261130000000000000 and kind='ExportTran'and requeststr like '%tran:Party Id="25"%') 
- (Select count(*) from tran where id>261101000000000000 and id<261130000000000000 and kind='ExportTran'and requeststr like '%tran:Party Id="28"%') 



ERROR:  User query might have needed to see row versions that must be removed.canceling statement due to conflict with recovery 

ERROR:  canceling statement due to conflict with recovery
SQL state: 40001
Detail: User query might have needed to see row versions that must be removed.



class Deque:
    def __init__(self):
        self.deque = []

    def addFront(self, item):
        self.deque.insert(0, item)

    def addTail(self, item):
        self.deque.append(item)

    def removeFront(self):
        if self.size() == 0:
            return None
        return self.deque.pop(0)

    def removeTail(self):
        if self.size() == 0:
            return None
        return self.deque.pop()

    def size(self):
        return len(self.deque)       

#7.1. Почему и как будет различаться мера сложности для addHead/removeHead и addTail/removeTail?
#Для моей реализации через динамический список
#addTail/removeTail выполняются за константное O(1) т.к. при удалении и добавлении в конец списка никаких манипуляций со списком не происходит(элементы не сдвигаются),иногда время тратится на изменение(сжатие/расширение) динамического массива, но это не влияет на амортизированное время выполнения O(1)
#addHead/removeHead выполняются за O(n), т.к. при добавлении или удалении из начала списка необходимо сдвинуть все элемтны динамического массива



#7.3.* Напишите функцию, которая с помощью deque проверяет, является ли некоторая строка палиндромом (читается одинаково слева направо и справа налево).

def isPalidrom(myString):
    if len(myString) == 0:
        return True
    tempDeque = Deque()
    for i in range(len(myString)):
        if myString[i] == ' ':
            continue
        tempDeque.addTail(myString[i])
    while tempDeque.size() > 1:
        tmp1 = tempDeque.removeTail()
        tmp2 = tempDeque.removeFront()
        if tmp1 != tmp2:
            return False
    return True        

#7.3.* Напишите функцию, которая с помощью deque проверяет, является ли некоторая строка палиндромом (читается одинаково слева направо и справа налево).

def isPalidrom(myString):
    if len(myString) == 0:
        return True
    tempDeque = Deque()
    for i in range(len(myString)):
        if myString[i] == ' ':
            continue
        tempDeque.addTail(myString[i])
    while tempDeque.size() > 1:
        tmp1 = tempDeque.removeTail()
        tmp2 = tempDeque.removeFront()
        if tmp1 != tmp2:
            return False
    return True 

  
  
#7.4.* Напишите метод, который возвращает минимальный элемент деки за O(1).
class Deque:
    def __init__(self):
        self.deque = []
        self.min_elems = []
        self.min_elem_head = None
        self.min_elem_tail = None

    def addFront(self, item):
        if self.min_elem_head == None:
            self.min_elem_head = item
            self.min_elems.insert(0, item)
        if item < self.min_elem_head:
            self.min_elem_head = item
            self.min_elems.insert(0, item)
        self.min_elems.append(min_elem_head)    
        self.deque.insert(0, item)

    def addTail(self, item):
        if self.min_elem_tail == None:
            self.min_elem_tail = item
            self.min_elems.append(item)
        if item < self.min_elem_tail:
            self.min_elem_tail = item
            self.min_elems.append(item)
        self.min_elems.append(min_elem_tail)    
        self.deque.append(item)

    def removeFront(self):
        if self.size() == 0:
            return None
        res = self.deque.pop(0)
        if res == self.min_elem_head:
            self.min_elem_head = self.min_elems.pop(0)                
        return res

    def removeTail(self):
        if self.size() == 0:
            return None
        res = self.deque.pop()
        if res == self.min_elem_tail:
            self.min_elem_tail = self.min_elems.pop()                
        return res    

    def size(self):
        return len(self.deque)
        
    def minElement(self):
        if self.min_elem_head < self.min_elem_tail:
            return self.min_elem_head
        return self.min_elem_tail
        
        
       
  
#7.5.* Реализуйте двустороннюю очередь с помощью динамического массива. 
#Методы добавления и удаления элементов с обоих концов деки 
#должны работать за амортизированное время o(1).
class Deque:
    def __init__(self):
        self.deque_head = []
        self.deque_tail = []

    def addFront(self, item):
        self.deque_head.append(item)

    def addTail(self, item):
        self.deque_tail.append(item)

    def removeFront(self):
        if self.size() == 0:
            return None
        if len(self.deque_head) == 0:
            self.deque_head = self.deque_tail[:(len(self.deque_tail) + 1) // 2]
            self.deque_head.reverse()
            self.deque_tail = self.deque_tail[(len(self.deque_tail) + 1) // 2:len(self.deque_tail)]
        return self.deque_head.pop()

    def removeTail(self):
        if self.size() == 0:
            return None
        if len(self.deque_tail) == 0:
            self.deque_tail = self.deque_head[:(len(self.deque_head) + 1) // 2]
            self.deque_tail.reverse()
            self.deque_head = self.deque_head[(len(self.deque_head) + 1) // 2:]
        return self.deque_tail.pop()

    def size(self):
        return len(self.deque_head) + len(self.deque_tail)  
