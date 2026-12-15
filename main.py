def test_login(user, password):
    if user == "admin" and password == "1233":
        print("Login successful")
    else:
        print("Login failed")

test_login("admin", "1233")
test_login("user", "0000")
