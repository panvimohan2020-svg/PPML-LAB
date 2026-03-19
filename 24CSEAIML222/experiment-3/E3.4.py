Math = int(input("Enter the mark secured in Math: "))
English = int(input("Enter the mark secured in English: "))
AIES = int(input("Enter the mark secured in AIES: "))
DAA = int(input("Enter the mark secured in DAA: "))
OS = int(input("Enter the mark secured in OS: "))

total_marks = Math + English + AIES + DAA + OS
percent = (total_marks / 500) * 100  

print("Total percentage scored:", percent)

if percent >= 90 and percent <= 100:
    print("Grade: A+")
else:
    if percent >= 80 and percent  <= 90:
        print("Grade: B+")
    else:
        if percent >= 70 and percent <= 80:
            print("Grade: C+")
        else:
            if percent >= 60 and percent <= 50:
                print("Grade: D+")
            else:
                if percent >= 50 and percent <= 40:
                    print("Grade: E+")
                else:
                    print("Grade: f, Fail")
