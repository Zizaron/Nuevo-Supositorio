def test_login(user, password):
    if user == "admin" and password == "1233":
        print("SUCCESS")
    else:
        print("FAILED")

test_login("admin", "1233")
test_login("user", "0000")
