import diagnostic
class Get_preventive_measure:
    preventive_measures = {
                    "Malaria": "Sleep under treated mosquito nets and use insect repellent.",
                    "Typhoid Fever": "Wash hands with soap and drink boiled or treated water.",
                    "Cholera": "Practice strict hand hygiene and ensure safe food preparation.",
                    "Schistosomiasis": "Avoid swimming or wading in freshwater lakes or streams.",
                    "Intestinal Worms": "Always wear shoes outdoors and wash hands after using the toilet.",
                    "Amoebic Dysentery": "Peel fruits before eating and avoid untreated water.",
                    "Dengue Fever": "Eliminate standing water around the home to prevent mosquito breeding.",
                    "Chickenpox": "Avoid close contact with infected individuals; get vaccinated.",
                    "Ringworm": "Keep skin clean/dry and do not share towels or clothing.",
                    "Trachoma": "Practice frequent face washing and improve environmental sanitation.",
                    "Asthma": "Identify and avoid triggers like dust, smoke, and strong odors.",
                    "Common Cold": "Wash hands frequently and avoid touching your face.",
                    "Measles": "Ensure full vaccination (MMR) and isolate during infection.",
                    "Tuberculosis": "Ensure good ventilation and cover mouth/nose when coughing.",
                    "HIV": "Practice safe sex, avoid sharing needles, and use PEP/PrEP if at risk.",
                    "Diabetes": "Maintain a healthy weight through balanced diet and regular exercise."
                }
                # Display Preventive Measures
                
    def get_preventive_measure(self,illness):
                #preventive_measures=diagnostic.DiagnosticSystem.preventive_measures
                #symptom_map= DiagnosticSystem.symptom_map
                
                return Get_preventive_measure.preventive_measures.get(illness, 'Consult a doctor for prevention.')