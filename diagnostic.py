import os

class DiagnosticSystem:
    """Contains logic for mapping symptoms to illnesses and general management."""
    
    
    symptom_map = {
        "1": {"illness": "Malaria", "desc": "High fever, shaking chills,Headache,Loss of appetite, and intense sweating"},
        "2": {"illness": "Typhoid Fever", "desc": "Gradual high fever,Loss of appetite, stomach pain, and faint pink spots"},
        "3": {"illness": "Cholera", "desc": "Sudden profuse 'rice-water' watery diarrhea and vomiting"},
        "4": {"illness": "Schistosomiasis", "desc": "Itchy rash after freshwater contact, blood in urine/stool"},
        "5": {"illness": "Intestinal Worms", "desc": "Abdominal bloating, anal itching, or visible worms in stools"},
        "6": {"illness": "Amoebic Dysentery", "desc": "Stools with blood and mucus, plus painful cramps"},
        "7": {"illness": "Dengue Fever", "desc": "Sudden high fever, pain behind eyes, severe joint pain"},
        "8": {"illness": "Chickenpox", "desc": "Itchy,Headache, blister-like red rash with fever"},
        "9": {"illness": "Ringworm", "desc": "Red, itchy, circular/ring-shaped scaly rash"},
        "10": {"illness": "Trachoma", "desc": "Eye redness, discharge, and light sensitivity"},
        "11": {"illness": "Asthma", "desc": "Difficulty breathing, wheezing, and chest tightness"},
        "12": {"illness": "Common Cold", "desc": "Runny nose, sneezing, and mild sore throat"},
        "13": {"illness": "Measles", "desc": "High fever, cough, and red-brown blotchy skin rash"},
        "14": {"illness": "Tuberculosis", "desc": "Persistent cough (3+ weeks), coughing blood, and night sweats"},
        "15": {"illness": "HIV", "desc": "Chronic fatigue, swollen lymph nodes, and rapid weight loss"},
        "16": {"illness": "Diabetes", "desc": "Extreme thirst, frequent urination, and blurred vision"}
    }

    def symptom_menu(self):
        print("\n--- SELECT OBSERVED SYMPTOMS ---")
        for key, data in DiagnosticSystem.symptom_map.items():
            print(f"{key}. {data['desc']}")
        approved_range = [str(i) for i in range(1, 17)]
        choice = input("\nEnter choice (1-16): ")
        if choice in approved_range:
            return DiagnosticSystem.symptom_map.get(choice)
        else:
            print("Enter the value in between (1-16)")
            choice = input("\nEnter choice (1-16): ")
            return DiagnosticSystem.symptom_map.get(choice)    

    def get_prescription(self, name, illness, age, weight, temp):
        """Returns recommended management approaches."""
        os.system('cls' if os.name == 'nt' else 'clear')
        if illness == "Malaria":
            return "Artemether-Lumefantrine based on weight, 3-day course."
        elif illness == "Typhoid Fever":
            return "Antibiotic treatment required (e.g., Azithromycin or Ciprofloxacin)."
        elif illness == "Cholera":
            return "Immediate Rehydration (ORS) and antibiotics."
        elif illness == "Schistosomiasis":
            return "Praziquantel treatment."
        elif illness == "Intestinal Worms":
            return "Anthelmintic medication (e.g., Albendazole)."
        elif illness == "Amoebic Dysentery":
            return "Metronidazole treatment."
        elif illness == "Dengue Fever":
            return "Supportive care (hydration, paracetamol). Avoid Ibuprofen/Aspirin."
        elif illness == "Ringworm":
            return "Topical antifungal cream (e.g., Clotrimazole)."
        elif illness == "Asthma":
            return "Bronchodilator Inhaler (e.g., Salbutamol) for acute relief."
        elif illness == "Tuberculosis":
            return "REFERRAL REQUIRED: Specialized DOTS facility."
        elif illness == "HIV":
            return "REFERRAL REQUIRED: Specialized HIV clinic."
        elif illness == "Diabetes":
            return "Metformin, regular glucose monitoring, and lifestyle changes."
        elif illness == "Common Cold":
            return "Supportive care: rest, hydration, and Vitamin C."
        elif illness == "Measles":
            return "Vitamin A supplementation and fever management."
        elif illness == "Chickenpox":
            return "Symptomatic treatment for rash and fever."
        elif illness == "Trachoma":
            return "Azithromycin treatment."
        return "Consult a medical officer for specialized diagnosis."

    
