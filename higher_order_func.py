higher-order function (HOF) is a function that either:
    1. takes another function as an argument, or
    2. returns a function as its output.
    
used to make code more flexible, reusable and dynamic.

eg.1.
def build_email(username, provider):
    if provide = "gmail":
        return f"{username}@gmail.com"
    elif provider = "ymail":
        return f"{username}@ymail.com"
    elif provider = "hotmail":
        return f"{username}@hotmail.com"
    else:
        return f"{username}@example.com"

print(build_email("gowtham", "gmail"))  #gowtham@gmail.com
print(build_email("rahul", "ymail"))  #rahul@ymail.com
print(build_email("abi", "hotmail"))  #abi@hotmail.com
print(build_email("john", "unknown"))  #john@example.com    

or

def gmail_email(username, domain="gmail.com"):
    return f"{username}@{domain}"

def ymail_email(username, domain="ymail.com"):
    return f"{username}@{domain}"

def hotmail_email(username, domain="hotmail.com"):
    return f"{username}@{domain}"

def build_email(username,email_func):
    return email_func(username) # gmail_email("gowtham")

print(build_email("gowtham", gmail_email)) #gowtham@gmail.com   
print(build_email("rahul", ymail_email)) #rahul@ymail.com
print(build_email("abi", hotmail_email)) #abi@hotmail.com

def email_builder(domain):
    def build_email(username):
        return f"{username}@{domain}"
    return build_email

gmail = email_builder("gmail.com") # build_email("gowtham") gowtham@gmail.com
ymail = email_builder("ymail.com")
hotmail = email_builder("hotmail.com")

print(gmail("gowtham"))    # gowtham@gmail.com    