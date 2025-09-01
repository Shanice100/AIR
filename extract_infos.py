import json
import os

def open_file(path):
        try:
                with open(path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                print(f"Le fichier {path} a été ouvert avec succès.")
                return lines
        except FileNotFoundError:
                print(f"Erreur : Le fichier {path} n'a pas été trouvé.")
        except Exception as e:
                raise RuntimeError(f"Une erreur s'est produite lors de l'ouverture du fichier : {e}")
 
def extract_air(path):
        dict = {}
       
        lines = open_file(path)
        for lines in lines:
                if lines.startswith("A-"):
                         line = lines.strip() 
                         print(line)
                         array = line.split(";", 2)
                         dict["ticketing_airline_names"] = array[0]
                         dict["airline_code"] = array[1]
                         dict["air_numeric code"] = array[1]
        
                if lines.startswith("D-"):
                        line = lines.strip()
                        print(line)
                        array = line.split(";", 16)
                        dict["air_creation_date"] = array[2]

                if lines.startswith("G-"):
                        line = lines.strip()
                        print(line)
                        array = line.split(";", 6)
                        dict["international_sales_indicator"] = array[1]

                if lines.startswith("H-"):
                         dict["segments"] = []
                         seg = {}
                         line = lines.strip()
                         print(line)
                         array = line.split(";", 2)
                         seg["tatoo_number"] = array[0]
                         array = line.split(";", 2)
                         seg["segment_number"] = array[1][0:3]
                         array = line.split(";", 3)
                         seg["stopover_indicateur"] = array[1][3:4]
                         array = line.split(";")
                         seg["origin_airport_code"] = array[1][4:7]
                         array = line.split(";")
                         seg["origin_city_name"] = array[2].strip()
                         array = line.split(";")
                         seg["destination_airport_code"] = array[3]
                         array = line.split(";")
                         seg["destination_city_name"] = array[4].strip()
                         array = line.split(";")
                         seg["airline_code"] = array[5][0:6]
                         array = line.split(";")
                         seg["flight_number"] = array[5][6:11]
                         array = line.split(";")
                         seg["class_of_service"] = array[5][11:13]
                         array = line.split(";")
                         seg["class_of_booking"] = array[5][13:15]
                         array = line.split(";")
                         seg["depature_date"] = array[5][15:20]
                         array = line.split(";")
                         seg["depature-time"] = array[5][20:25]
                         array = line.split(";")
                         seg["arrival_time"] = array[5][25:30]
                         array = line.split(";")
                         seg["arrival_date"] = array[5][30:35]
                         array = line.split(";")
                         seg["statut_code"] = array[6]
                         array = line.split(";")
                         seg["pnr_statut_code"] = array[7]
                         array = line.split(";")
                         seg["meal_code"] = array[8]
                         array = line.split(";")
                         seg["number_of_stop"] = array[9]
                         array = line.split(";")
                         seg["equipment_type"] = array[10]
                         array = line.split(";")
                         seg["entertainment_code"] = array[11]
                         array = line.split(";")
                         seg["shared_designator_commuter"] = array[12]
                         array = line.split(";")
                         seg["baggage_allowance"] = array[13]
                         array = line.split(";")
                         seg["check-in_terminal"] = array[14]
                         array = line.split(";")
                         seg["check-in_time"] = array[15]
                         array = line.split(";")
                         seg["electronic_ticket"] = array[16]
                         array = line.split(";")
                         seg["flight_duration_time"] = array[17]
                         array = line.split(";")
                         seg["flight_non-smoking_indicator"] = array[18]
                         array = line.split(";")
                         seg["geografical_mileage"] = array[19]
                         array = line.split(";")
                         seg["real_e-ticket"] = array[20]
                         array = line.split(";")
                         seg["real_e-coupon"] = array[21]
                         array = line.split(";")
                         seg["e-ticket_coupon_sequence"] = array[22]
                        #array = line.split(";")
                        #print(array[23])
                        #seg["total_number_of_e-ticket"] = array[23][0:2]
                         dict["segments"].append(seg)

                if lines.startswith("I-"):
                        line = lines.strip()
                        print(line)
                        array = line.split(";", 6)
                        dict["passenger_number"] = array[1]
                        array = line.split(";")
                        dict["passenger_name"] = array[1]

                if lines.startswith("T-"):
                        line = lines.strip()
                        print(line)
                        array = line.split("-", 2)
                        dict["ticket_type"] = array[1]
                        array = line.split("-", 3)
                        dict["numeric_airline_code"] = array[1]
                        array = line.split("-", 7)
                        dict["ticket_number"] = array[2]
          
             
        return dict

def load_air(path):
        try:
                dict = extract_air(path)
                print(dict)
                if dict:
                        base_name = os.path.basename(path)
                        name, _ = os.path.splitext(base_name)
                        print(f"Extraction des informations du fichier {name}.AIR...")
                        output_path = f"./output/{name}.json"
                        with open(output_path, "w", encoding="utf-8") as fichier:
                                        json.dump(dict, fichier, indent=4)
                        print(f"Les informations ont été extraites et enregistrées dans {output_path}.")
                else:
                        print("Aucune information à extraire.")
        except Exception as e:
                print(f"Une erreur s'est produite : {e}")