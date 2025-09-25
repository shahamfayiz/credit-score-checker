
def credit_score_checker(name,payment_history,credit_utilization,credit_history_length, credit_mix, new_credit_inquiries):

    score = 0

        
    if payment_history >= 98:
        score += 35
    elif payment_history >= 95:
        score += 30
    elif payment_history >= 90:
        score += 25
    else:
        score += 15

    
    if credit_utilization < 10:
        score += 30
    elif credit_utilization < 30:
        score += 25
    elif credit_utilization < 50:
        score += 15
    else:
        score += 5

    
    if credit_history_length >= 10:
        score += 15
    elif credit_history_length >= 5:
        score += 10
    else:
        score += 5

    
    if credit_mix >= 3:
        score += 10
    elif credit_mix == 2:
        score += 7
    elif credit_mix == 1:
        score += 4
    else:
        score += 0

    
    if new_credit_inquiries == 0:
        score += 10
    elif new_credit_inquiries <= 2:
        score += 7
    elif new_credit_inquiries <= 5:
        score += 4
    else:
        score += 1

    return score

def classify_cibil_score(cibil_score):
    if cibil_score >= 750:
        return "Excellent"
    elif cibil_score >= 700:
        return "Good"
    elif cibil_score >= 650:
        return "Fair"
    elif cibil_score >= 600:
        return "Poor"
    else:
        return "Very Poor"


def payment_history_ratio():
    try:
        on_time = int(input("Enter the number of on-time payments: "))
        total = int(input("Enter the total number of payments made: "))

        if total == 0:
            print("Total payments cannot be 0.")
            return 0

        ratio = (on_time / total) * 100
        return ratio

    except ValueError:
        print("Invalid input.Enter a valid input.")
        return 0
    
def credit_utilization_ratio():
    try:
        total_credit_used = int(input("Enter the total credit used: "))
        total_credit_limit = int(input("Enter the total credit limit: "))

        if  total_credit_limit == 0 or total_credit_used == 0:
            print("Total payments cannot be 0.")
            return 0

        ratio = (total_credit_used / total_credit_limit) * 100
        return ratio

    except ValueError:
        print("Invalid input.Enter a valid input.")
        return 0  

print
def credit_history_ratio():
    try:
         sum_all_credit = int(input("Enter the sum of all credit accounts age(year): "))
         no_accounts = int(input("Enter the total number of accounts: "))

         if no_accounts == 0 or sum_all_credit == 0:
            print("Total payments cannot be 0.")
            return 0

         length = sum_all_credit / no_accounts
    
         return length

    except ValueError:
        print("Invalid input.Enter a valid input.")

def convert_to_cibil_score(score_100):
    return int(300 + (score_100 / 100) * 600)      


def check_score():

    print("___Credit Score Checker(CIBIL MODEL)___")

    
    
    try:

        name = input("Enter your fullname: ")
        payment_history = float(payment_history_ratio())
        credit_utilization = float(credit_utilization_ratio())
        credit_history_length = int(credit_history_ratio())
        credit_mix = int(input("Enter number of different types of credit (e.g., loan, card, mortgage): "))
        new_credit_inquiries = int(input("Enter number of new credit inquiries in the last year: "))

        score_100 = credit_score_checker(name, payment_history, credit_utilization, credit_history_length, credit_mix, new_credit_inquiries)
        cibil_score = convert_to_cibil_score(score_100)
        classification = classify_cibil_score(cibil_score)




        print(f"\n{name}, your estimated credit score is: {cibil_score}/900")
        print(f"CIBIL Credit Rating: {classification}")

        f = open("statement.txt","w")
        f.write("--your credit score--\n")
        f.write("----------------------\n")
        f.write(f"{name}, your estimate credit score is: {cibil_score}/900\n")
        f.write(f"CIBIL credit rating: {classification}\n") 
        f.write("------------------------\n")
        f.write("Thank you for using Credit Score Check")

    except ValueError:
        print("Enter a valid input.")

       
check_score()




    






        
   