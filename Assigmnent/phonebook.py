contacts = {}
while True:

    menu = int(input("""Please select from the below list
                     1.Display
                     2.Add
                     3.Delete
                     4.Update
                     5.Exit"""))
    
    if menu == 1:
        display_menu = int(input("""Please select from the displaying options
                                 1.Display the entire contact
                                 2.Displat invidual contact details """))
        if display_menu == 1:
            if contacts == {}:
                print("There is no contacts in the phone book")
            else:
                print(contacts)
        elif display_menu == 2:
            
            input_name=input("Enter the name")
            
            if input_name in contacts:
                print(contacts[input_name])
            elif contacts == {}:
                print("There is no contacts in the phonebook")
            else:
                print("The entered contact is not there in the phonebook")
        else:
            print("You have entered the wrong input")
        
        

    elif menu == 2:
        name = input("Please enter the contact name")
        display_name = name
        display_name = {}
        
        phone_empty = []
        phone_number = int(input("Enter the contact number"))
        phone_empty.append(phone_number)

        while True:
            
            add_on = int(input("""ADD MORE?
                               1.YES
                               2.NO"""))
            if add_on == 1:
                phone_number = int(input('ENter the contact number'))
                phone_empty.append(phone_number)
            elif add_on == 2:
                break
            else:
                print("Enter the correct input")
        
            
        email = input("Enter the emial id")
        address = input("Enter the address")
        
        display_name["phone number"] = phone_empty
        display_name["email"] = email
        display_name["Adress"] = address
        contacts[name] = display_name
        print(contacts)

    elif menu == 3:
        delete_name = input("Enter the name to be deleted")
        if delete_name in contacts:
            contacts.pop(delete_name)
            print(contacts)
        else:
            print("You have entered wrong name")

    elif menu == 4:
        update_name = input("Please select the name")

        if update_name in contacts:

            update_key = int(input("""Please enter select from the below list to update
                                1.Contact Name
                                2.Phone number
                                3.Email
                                4.Address
                                """))
            if update_key == 1:
                new_name = input("Enter the new name")
                
                contacts[new_name] = contacts.pop(update_name)
                
                print(contacts)

            elif update_key == 2:
                phones = contacts[update_name]["phone number"]
                old_number = int(input("Enter the number to update"))

                if old_number in phones:
                    new_number = int(input("Enter the new number"))
                    index = phones.index(old_number)
                    phones[index] = new_number
                    print(contacts)
                else:
                    print("The entered contact is not in the contact list")



            elif update_key == 3:
                new_email = input("Enter the updated email")
                contacts[update_name]["email"] = new_email
                print(contacts)

            elif update_key == 4:
                new_update = input("Enter the updated address")
                contacts[update_name]["adress"] = new_update
                print(contacts)
            else:
                print("Enter the correct input")
        else:
            print("The entered name is not in contacts")

    elif menu == 5:
        break
    else:
        print("Enter the correct input")