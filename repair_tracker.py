repairs = []
def display_repair(repair):
    print()
    print("========== RECORD OF REPAIRS ==========")

    print(f"Customer: {repair['name']}")
    print(f"Service Date: {repair['date']}")

    print()
    print(f"Vehicle Year: {repair['year']}")
    print(f"Vehicle Make: {repair['make']}")
    print(f"Vehicle Model: {repair['model']}")
    print(f"Engine Size: {repair['engine']}")
    print(f"Mileage: {repair['mileage']}")

    print()
    print(f"Repair: {repair['repair']}")
    print(f"Labor: ${repair['labor']:.2f}")
    print(f"Parts: ${repair['parts']:.2f}")
    print(f"Price: ${repair['price']:.2f}")

    print()
    print(f"Additional Notes: {repair['notes']}")
    print("=======================================")
def calculate_repair_cost(labor, parts):
    total = labor + parts
    return total
while True:
        print("Nova Automotive")
        print("1. Add Repair")
        print("2. View Repairs")
        print("3. Search Repairs")
        print("4. Exit")
        
        option = input("Choose your option: ")

        if option == "1":
            customer_name = input("Customer Name: ")
            date_of_service = input("Date Of Service: ")
            # Vehicle Year validation
            while True:
                try:
                    year = int(input("Year Of Vehicle: "))

                    if year < 1950 or year > 2027:
                        print("Invalid vehicle year. Try again.")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid year.")
            make = input("Make Of Vehicle: ")
            model = input("Model Of Vehicle: ")
            engine_size = input("Engine Size: ")
            # Mileage validation
            while True:
                    try:
                        mileage = int(input("Mileage At Service: "))

                        if mileage < 0:
                            print("Mileage cannot be negative. Try again.")
                        else:
                            break

                    except ValueError:
                         print("Please enter a valid whole number.")
            repair_performed = input("Repair Performed: ")
            # Labor Cost Validation
            while True:
                try:
                    labor = float(input("Labor Cost: $"))

                    if labor < 0:
                        print("Labor cannot be negative. Try again.")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid labor cost.")
            # Part Cost Validation
            while True:
                try:
                    parts = float(input("Parts Cost: $"))

                    if parts < 0:
                        print("Parts cannot be negative. Try again.")
                    else:
                        break

                except ValueError:
                    print("Please enter a valid parts cost.")
            total_cost = calculate_repair_cost(labor,parts)

            notes = input("Additional Notes: ")

            #Dictionary below
            repair = {
                "name": customer_name,
                "date": date_of_service,
                "year": year,
                "make": make,
                "model": model,
                "engine": engine_size,
                "mileage": mileage,
                "repair": repair_performed,
                "labor": labor,
                "parts": parts,
                "price": total_cost,
                "notes": notes 
            }
            repairs.append(repair) 
        elif option == "2": 
            for repair in repairs:
                display_repair(repair)
        elif option == "3":
             while True:
                print()
                print("========== SEARCH REPAIRS ==========")
                print("1. Search By Customer")
                print("2. Search By Vehicle Make")
                print("3. Search By Vehicle Model")
                print("4. Return To Main Menu")
                print("====================================")

                search_option = input("Select an option: ")
                if search_option == "4":
                     break
                elif search_option == "1":
                    found = False

                    search_customer = input("Search by Name: ")

                    for repair in repairs:
                        if repair["name"].lower() == search_customer.lower():
                            found = True

                            display_repair(repair)

                    if not found:
                        print("No matching customers found.")

                elif search_option == "2":
                     found = False

                     search_make = input("Search by Make: ")

                     for repair in repairs:
                        if repair["make"].lower() == search_make.lower():
                            found = True

                            display_repair(repair)
                     if not found:
                      print("No matching vehicles found.")
                elif search_option == "3":
                     found = False

                     search_model = input("Search by Model: ")     

                     for repair in repairs:
                          if repair["model"].lower() == search_model.lower():
                            found = True 

                            display_repair(repair)
                     if not found:
                        print("No matching models found.")
                     
        elif option == "4": 
            print("Exit")
            break
        else:
            print("Invalid Response")