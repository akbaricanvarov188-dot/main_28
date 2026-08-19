while True:
    javob = input("Python qaysi dasturlash tili? ")

    if javob.lower() == "dasturlash tili":
        print(True)
        break
    else:
        print(False)



while True:
    son = int(input("Son kiriting: "))

    if son == 25:
        print(True)
        break
    else:
        print(False)



while True:
    login = input("Login: ")
    parol = input("Parol: ")

    if login == "admin" and parol == "python123":
        print(True)
        break
    else:
        print(False)