
def get_str(msg):
    name = input(f"{msg}: ").strip().lower()
    return name    

def get_num(msg):
    while True:
        try:
            num = int(input(f"{msg}:").strip())
            if num <= 0:
                print("only positive num !!") 
                continue
            return num
        except ValueError:
            print("only int !!")  
              