import random as r

def guess():

    print("**********Number Guessing*********")
    print("Instructions")
    print("1.Guess and Enter the Number")
    print("2.If not, Try once more ")

    a=r.randint()

    try:
        z=0
        b=int(input("Guess the Number(1-100):"))
        if not b.isdigit():
            print("Enter a Number!!!")

        if b<1 or b>100:
            print("Enter between the specified range!!!")    

            if b==a:
                print("Yes, you guessed it right!")

            elif a>b:
                print("Guess a little lower!")

            elif a<b:
                print("Guess a little higher")
            
            
    except IOError:
        print("Enter valid input")


def main_():
    while True:
        guess()
        ch=input("Would you like to try again?(Yes/No):")

        if ch not in ["Yes","yes","YES"] or ["NO","No","no"]:
            print("Thank You for Playing")
            break
main_()