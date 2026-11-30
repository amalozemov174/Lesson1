class Stack:
    def __init__(self):
        self.stack = []

    def size(self):
        return len(self.stack)

    def pop(self):
        if self.size() == 0:
            return None
        else:
            return self.stack.pop()

    def push(self, value):
        self.stack.append(value)

    def peek(self):
        if self.size() == 0:
            return None
        else:
            return self.stack[self.size() - 1]
            
class HeadStack(Stack):
    
    def pop(self):
        if self.size() == 0:
            return None
        return self.stack.pop(0)

    def push(self, value):
        self.stack.insert(0, value)

    def peek(self):
        if self.size() == 0:
            return None
        return self.stack[0]  
		
		
def isBalanced(symbols_str):
    s1 = Stack()
    res = True
    for c in symbols_str:
        if c == '(':
            s1.push(c)
            continue
        if s1.size() == 0:
            return False
        s1.pop()
    if s1.size() == 0:
        res = True
    else:
        res = False
    return res
	
def isBalancedDiff(symbols_str):
    s1 = Stack()
    res = True
    for c in symbols_str:
        if c == '(':
            s1.push(c)
            continue
        elif c == '{':
            s1.push(c)
            continue
        elif c == '[':
            s1.push(c)
            continue
        if s1.size() == 0:
            return False
        tmp = s1.pop()
        if tmp == '(' and c == ')':
            continue
        elif tmp == '{' and c == '}':
            continue
        elif tmp == '[' and c == ']':
            continue
        else:
            return False
    if s1.size() == 0:
        res = True
    else:
        res = False
    return res 




class Stack:
    def __init__(self):
        self.stack = []
        self.stack_min = []

    def size(self):
        return len(self.stack)

    def pop(self):
        if self.size() == 0:
            return None
        else:
            self.stack_min.pop()
            return self.stack.pop()

    def push(self, value):
        if self.size() == 0:
            self.stack_min.append(value)
        elif value < self.stack_min[self.size() - 1]:
            self.stack_min.append(value)
        else:
            self.stack_min.append(self.stack_min[self.size() - 1])
        self.stack.append(value)

    def peek(self):
        if self.size() == 0:
            return None
        else:
            return self.stack[self.size() - 1]
            
    def minVal(self):
        if len(self.stack_min) == 0:
            return None
        return self.stack_min[len(self.stack_min) - 1]	
		
		
		
		
class Stack:
    def __init__(self):
        self.summ = 0
        self.stack = []
        self.stack_min = []

    def size(self):
        return len(self.stack)

    def pop(self):
        if self.size() == 0:
            return None
        else:
            self.summ -= self.stack[self.size() - 1]
            self.stack_min.pop()
            return self.stack.pop()

    def push(self, value):
        if self.size() == 0:
            self.stack_min.append(value)
        elif value < self.stack_min[self.size() - 1]:
            self.stack_min.append(value)
        else:
            self.stack_min.append(self.stack_min[self.size() - 1])
        self.summ += value
        self.stack.append(value)

    def peek(self):
        if self.size() == 0:
            return None
        else:
            return self.stack[self.size() - 1]
            
    def minVal(self):
        if len(self.stack_min) == 0:
            return None
        return self.stack_min[len(self.stack_min) - 1]
        
    def avgVal(self):
        if self.size() == 0:
            return None
        return self.summ / self.size()  		
