encapsulation
class Order:
    def __init__(self, customer_name, items, total_amount, discount):
        self.customer_name = customer_name  #public
        self.items = items                  #public
        self.__total_amount = total_amount  #private
        self.__discount = discount          #private
        
    def __calculate_final(self): #private helper method
        return self.__total_amount - self.__discount
    
    def _get_admin_view(self):  #protected method
        return {
            "customer": self.customer_name,
            "items": self.items,
            "total amount": f"{self.__total_amount}",
            "discount applies": f"{self.__discount}",
            "final bill": f"{self.__calculate_final()}"
        }
    def get_customer_view(self): #public method
        return {
            "customer": self.customer_name,
            "items": self.items,
            "final bill": f"{self.__calculate_final()}"
        }
class AdminPortal:
    def show_order(self, order):
        return order.get_customer_view()  #allowed but protected

class CustomerApp:
    def show_order(self, order):
        return order.get_customer_view()   #safe public method

order = Order("Yesh", ["pizza", "pepsi"], 600, 150)  

admin = AdminPortal()
customer = CustomerApp()

print("admin view:")
print(admin.show_order(order))

print("\n" "customer view:")
print(customer.show_order(order))

admin view:
{'customer': 'Yesh', 'items': ['pizza', 'pepsi'], 'final bill': '450'}

customer view:
{'customer': 'Yesh', 'items': ['pizza', 'pepsi'], 'final bill': '450'}


** Process exited - Return Code: 0 **

     
