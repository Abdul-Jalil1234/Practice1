import os
# Correctly import modules from local file structures
import diagnostic
import prescription
from patient import Patient
from database import DatabaseManager

def main():
    is_running = True
    # Instantiating the diagnostic module system outside the loop
    sys = diagnostic.DiagnosticSystem()
    prvm=prescription.Get_preventive_measure()
    db = DatabaseManager()
    
    while is_running:
        view_history = ''
        print("\n" + "="*40)
        print("      PATHOCHECK DIAGNOSTIC SYSTEM      ")
        print("="*40)
        print("       Main Menu     ")
        print("="*40)
        
        has_started = True
        while has_started:
            try:
                response = int(input("1. Check patient\n2. See patient History\n3. Exit\n4. See preventive measure\nEnter a choice:  "))
            except ValueError:
                print("Enter a valid numerical choice (1-4)")
                continue

            if response == 1:
                patient_instance = Patient()
                name, age, weight, temp = patient_instance.get_user_data() 
                
                if name is None:
                    print("Invalid input values. Returning to menu.")
                    continue

                selection = sys.symptom_menu()
                if selection:
                    illness = selection['illness']
                    # Variables aligned with your class method definition sequence
                    drug_prescription = sys.get_prescription(name, illness, age, weight, temp)
                    preventive_measure = prvm.get_preventive_measure(illness)
                    
                    # Display Report
                    print(f"\n{'='*45}\n         DIAGNOSTIC REPORT\n{'='*45}")
                    print(f"PATIENT:   {name.upper()}\nDIAGNOSIS: {illness.upper()}")
                    print(f"STATS:     {age} yrs | {weight} kg | {temp}°C")
                    print("-" * 45)
                    print(f"ACTION:    {drug_prescription}")
                    print(f"Preventive Measure:  {preventive_measure}")
                    if temp >= 40.0:
                        print("\n[ALERT] High fever detected. Urgent referral required!")
                    print("="*45)
                    
                    db.init_db()  
                    db.save_record(name, age, weight, temp, illness, drug_prescription)  
                    
                    while True:
                        view_history = input("Do you want to see patient history ? [Y/N]  ").upper()
                        if view_history == 'Y':
                            db.view_records()
                            break
                        elif view_history == 'N':
                            break
                        else:
                            print("Invalid choice")  

                cont = input("\nGo back to main menu/Exit ?  (y/n): ").lower()
                if cont == 'n':
                    print("System exiting. Stay safe!")
                    is_running = False
                    has_started = False
                    break
                elif cont == 'y':
                    break # Break inner loop to redraw the Main Menu
                else:
                    print("invalid choice") 

            elif response == 2:
                if os.path.exists("pathocheck_patients_records.db"):
                    db.view_records()
                else:
                    print("There are no records available at this moment\nCheck a patient to start storing records")
                break

            elif response == 3:
                print("System exiting. Stay safe!")
                is_running = False
                has_started = False
                break 

            elif response == 4:
                count = 1
                for key in sys.preventive_measures.keys():
                    print(f"{count}. {key}")
                    count += 1
                while True:
                    approved_range = [str(i) for i in range(1, 17)]
                    option = input("Enter a matching choice of disease(1-16): ")
                    if option in approved_range:
                        illness = sys.symptom_map.get(option)['illness']
                        measure = sys.get_preventive_measure(illness)
                        print(f"\n{illness} : {measure}")
                        break
                    else:
                        print("Invalid choice. Enter a valid choice (1-16)")
                break
            else:
                print("Enter a valid choice (1-4)")

if __name__ == "__main__":
    main()
