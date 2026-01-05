polymorphism
abstraction
from abc import ABC, abstractmethod
# architect defines the plan
class FeaturePlan(ABC):
    @abstractmethod
    def login(self):
        pass
    
    @abstractmethod
    def logout(self):
        pass
# developer implements it
class WebApp(FeaturePlan):
    def login(self):
        print("Webapp Login Done")
    
    def logout(self):
        print("WebApp Logout Done")

# team lead checks functionality
app = WebApp()
app.login()
app.logout()        
        