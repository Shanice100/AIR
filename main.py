from extract_infos import load_air
import os
def extract_all_air_infos(air_folder):
    """
    Parcourt tous les fichiers dans le dossier 'air_folder' et extrait les informations de chaque fichier AIR.
    """
    for filename in os.listdir(air_folder):
        if filename.endswith(".AIR"):
            filepath = os.path.join(air_folder, filename)
            # Charger le fichier AIR
            load_air(filepath)
            # Extraire les informations du fichier AIR
            print(f"Infos extraites de {filename} et enregistrées dans ticket.json")
# Appeler la fonction pour traiter tous les fichiers AIR dans le dossier './air'
extract_all_air_infos("./air")