pure function impure function
impure function eg.
total=0

def add(amount):
    global total
    total += amount
    print("i am from add()", total)

def test()
    print("i am from test()", total)

add(2)
test()

o/p
i am from add() 2 
i am from test() 2

pure function eg.
total=0

def add(amount):
    total = 0
    total += amount
    print("i am from add()", total)

def test()
    print("i am from test()", total)

add(2)
test()

o/p
i am from add() 2 
i am from test() 0   