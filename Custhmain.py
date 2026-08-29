import Custfunction  as function
check = False
while not check:
    check, row = function.login_user()
def main():
    choice=function.menu_user(row)
    function.action(choice,row)

def run():
    while True:
        try:
            main()
        except Exception as e:
            print(f"Error: {e}")
        cont = input("Do you want to perform another operation? [y/n]: ")
        if cont.lower() == 'n':
            break