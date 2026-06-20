from time import sleep

print("Simulation GPIO")

while True:
    choix = input(
        "\nAppuyez sur :\n"
        "1 = Bouton pressé\n"
        "2 = Bouton relâché\n"
        "3 = Bouton maintenu\n"
        "q = Quitter\n"
        "Votre choix : "
    )

    if choix == "1":
        print("LED ON")
    elif choix == "2":
        print("LED OFF")
        print("BUZZER OFF")
    elif choix == "3":
        print("BUZZER ON")
    elif choix.lower() == "q":
        break

    sleep(0.1)