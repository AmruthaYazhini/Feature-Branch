def signup(username,password):
    if username and password:
        return "Signup Successful"
    else:
        return "Invalid Details"
print(signup("Amrutha","12356"))

def login(username, password):
    if username == "Amrutha" and password == "12345":
        return "Login Successful"
    else:
        return "Login Failed"

print(login("Amrutha", "12345"))