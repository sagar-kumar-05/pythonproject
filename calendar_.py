import calendar 

while True:
    print("\n--------------------- MY  CALENDAR -----------------------------")
    year=int(input("Enter Year :- "))
    month=int(input("Enter Month :- "))

    print("\n", calendar.month(year,month))

    # day_check = input("Enter a day (M,T,W..... OR 1-7)/n for no: ").upper()

    # if day_check != "N":
    #     match day_check:
           
    #         case "M" | "1":
    #          print("Monday")
    #         case "T" | "2":
    #          print("Tuesday")
    #         case "W" | "3":
    #          print("Wednesday")
    #         case "TH"| "4":
    #          print("Thursday")
    #         case "F" | "5":
    #          print("Friday")
    #         case "SAT"| "6":
    #          print("Saturday")
    #         case "S" | "7":
    #          print("Sunday")
    #         case _:
    #          print("Invalid Day")   