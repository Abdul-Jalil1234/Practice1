class Patient:
    def get_user_data(self):
        print("\n" + "="*40)
        print("      PATHOCHECK DIAGNOSTIC SYSTEM      ")
        print("="*40)
        while True:
            try:
                name = input("Enter patient name: ")
                age = input("Enter patient age (years): ")
                weight = input("Enter patient weight (kg): ")  
                temp = input("Enter body temperature (°C): ")
                if name.isalpha() and age.isdigit() and weight.isdigit() and temp.replace('.', '', 1).isdigit():
                    return name, float(age), float(weight), float(temp)
                else:
                    print(">> Error: Please enter numerical values for vitals and name should be alphabets")   
            except ValueError:     
                return None, None, None, None
