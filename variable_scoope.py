variable scope
L ----> E ----> G ----> B       local,enclosing,global,builtin.

L local variable
if a variable is defined inside a function then it is local variable.
eg. 
def order():
    food = 'rice'
    print('your order is :',food)
    
order() 

E enclosing (nested function)
def cart():
    discount = 10

    def checkout():
        print('applying discount:', discount)        
        
    return checkout()
cart()

G global
user_id = 'yesh'
def homepage():
    print('welcome:',user_id)
def profile():
    print('welcome to the profile page:',user_id)

homepage()
profile()    