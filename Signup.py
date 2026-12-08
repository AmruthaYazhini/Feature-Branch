def signup(username,password):
    if username and password:
        return "Signup Successful"
    else:
        return "Invalid Details"
print(signup("Amrutha","12356"))