import Techfunction as function
check = False
while not check:
    check, row = function.login()
def main():
    choice=function.menu(row)
    function.handle_action(choice,row)

def run_technician():
    while True:
        try:
            main()
        except Exception as e:
            print(f"Error: {e}")
        cont = input("Do you want to perform another operation? [y/n]: ")
        if cont.lower() == 'n':
            break