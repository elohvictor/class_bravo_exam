import exam_functions

#1a
email = input("Enter your email:")
valid_email = exam_functions.is_valid_email(email)
print(valid_email)

#1b
password = input("Enter password: ")
valid_password = exam_functions.is_password_valid(password)
print(valid_password)

#1c
register_user = exam_functions.is_valid_email(email) and exam_functions.is_password_valid(password)
print(register_user)