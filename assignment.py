# You can remove 'pass' if you written code in the function
# Each node is a list: [Data, Pointer]. A pointer of -1 means "points to nothing".

# Exercise 1
LinkedList = []
FirstNode = -1
FirstEmpty = 0
for x in range(6):
    LinkedList.append([-1, x + 1])
LinkedList[5][1] = -1


def IsEmpty():
    return FirstNode == -1

def IsFull():
    return FirstEmpty == -1

# Exercise 2
def Traverse():
    global LinkedList, FirstNode
    lst = []
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        lst.append(LinkedList[CurrentPointer][0])
        CurrentPointer = LinkedList[CurrentPointer][1]
    return lst


# Exercise 3
def Search(Data):
    global LinkedList, FirstNode
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        if LinkedList[CurrentPointer][0] == Data:
            return CurrentPointer
        CurrentPointer = LinkedList[CurrentPointer][1]
    return -1


def CountNodes():
    global LinkedList, FirstNode
    s=0
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        s += 1
        CurrentPointer = LinkedList[CurrentPointer][1]
    return s


# Exercise 4
def InsertFront(Data):
    global LinkedList, FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = FirstNode
    FirstNode = NewNode
    return True


# Exercise 5
def InsertEnd(Data):
    global LinkedList, FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = -1
    if FirstNode == -1:
        FirstNode = NewNode
    else:
        CurrentPointer = FirstNode
        while LinkedList[CurrentPointer][1] != -1:
            CurrentPointer = LinkedList[CurrentPointer][1]
        LinkedList[CurrentPointer][1] = NewNode
    return True

