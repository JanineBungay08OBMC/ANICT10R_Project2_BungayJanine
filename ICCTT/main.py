
print("--- Step 1: Registration ---")
my_saved_email = input("Create an email: ")
my_saved_pass = input("Create a password: ")

print("\n" * 20) 

print("--- Step 2: Login ---")
email_check = input("Email: ")
pass_check = input("Password: ")

if email_check == my_saved_email and pass_check == my_saved_pass:
    print("Welcome! You logged into your own account.")
else:
    print("That doesn't match what you registered!")