def show_history():
    file=open("HISTORY_FILE.txt", "r")
    lines=file.readlines()
    if len(lines)==0:
        print("No history found.")
    else:
        print("History of performed operations:")
        for line in reversed(lines):
            print(line.strip())

def clear_history():
    file=open("HISTORY_FILE.txt", "w")
    file.close()
    print("History cleared successfully.")

def save_to_history(equation,result):
    file=open("HISTORY_FILE.txt", "a")
    file.write(equation + " = " + str(result) + "\n")
    file.close()

#es function me excepton handling bhi add karna chahiye taki agar user ne galat input diya to program crash na ho.
#like try-except block ka use karke user input ko handle karna chahiye. Agar user ne galat format me input diya
#to program ko crash hone se bachana chahiye aur user ko ek error message dikhana chahiye.

#oops ka bhi concept bhi use kar sakte hain.
def calculate(user_input):
    parts=user_input.split()
    if len(parts)!=3:
        print("Invalid input format. Please enter in the format: number1 operator number2 (e.g., 5 + 3)")
        return None

    num1=float(parts[0])
    op=parts[1]
    num2=float(parts[2])

    if op=='+':
        result=num1+num2
    elif op=='-':
        result=num1-num2
    elif op=='*':
        result=num1*num2
    elif op=='/':
        if num2==0:
            print("Error: Division by zero is not allowed.")
            return None
        result=num1/num2
    elif op=='//':
            if num2==0:
                print("Error: Division by zero is not allowed.")
                return None
            result=num1//num2
    elif op=='%':
            result=num1%num2
    else:
        print("Invalid operator. Please use one of the following: +, -, *, /, //, %, &, |, ^")
        return None

    if int(result)==result:
        result=int(result)
    print(f"Result: {result}")
    save_to_history(user_input, result)

def main():
    print("Welcome to the Calculator!")
    while True:
        user_input=input("Enter an equation (or type 'history' to view history, 'clear' to clear history, or 'exit' to quit): ").strip()
        if user_input.lower()=='exit':
            print("Thank you for using the calculator. Goodbye!")
            break
        elif user_input.lower()=='history':
            show_history()
        elif user_input.lower()=='clear':
            clear_history()
        else:
            calculate(user_input)

main()