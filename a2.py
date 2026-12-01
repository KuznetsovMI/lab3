import string
password = input('введите пароль')
errors = list()

if  len(password) != 8:
    errors.append('длина меньше 8 символов')
if password == password.lower() or password == password.upper():
    errors.append('впароле нет загланвых или  маленьких букв')

if not any(symbol.isdigit() for symbol in password):
    errors.append("в пароле нет цифр")

znaki  = "#*-"
proverka = False
for symbol in password:
    if symbol in znaki:
        proverka = True
        break
if not proverka:
    errors.append('нет специальных знаков')

allowed = string.ascii_uppercase + string.ascii_lowercase + string.digits + "*-#"
if not all(symbol in allowed for symbol in password):
    errors.append("в пароле используются непредусмотренные символы")
if len(errors) == 0:
    print("нормальный пароль")
else:
    for error in errors:
        print(error)


