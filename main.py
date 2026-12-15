def test_login(user, password):
    if user == "admin" and password == "1235":
        print("Login successful")
    else:
        print("Login failed")

test_login("admin", "1235")
test_login("user", "0000")
