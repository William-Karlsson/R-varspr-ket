from core.översättare import översätt_till_rövarspråk, översätt_från_rövarspråk

def visa_huvudmeny() -> None:
    print("Välkommen till Rövarsspråksöversättaren!")
    print("1. Till rövarspråket")
    print("2. Från rövarspråket")
    print("3. Avsluta")

    val = input("Välj ett alternativ: ")

    if val == "1":
        text = input("Skriv text att översätta: ")
        print(översätt_till_rövarspråk(text))

    elif val == "2":
        text = input("Skriv text att översätta: ")
        print(översätt_från_rövarspråk(text))

    elif val == "3":
        print("Hejdå!")
        return False # Väldigt meh sätt att gå ut ur ett program på men det fungerar

    else:
        print("Ogiltigt val.")

    return True


while True:
    if visa_huvudmeny() == False:
        break