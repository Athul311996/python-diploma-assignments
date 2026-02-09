cart={}

while True:
    menu = int(input("""Please select from the below list
                     1.Display
                     2.Add
                     3.Delete
                     4.Update
                     5.Exit"""))
    
    if menu ==1:
        display_menu = int(input("""Please select from the display options
                                 1.Display the entire cart
                                 2.Display individual items in the cart"""))
        if display_menu == 1:
            if cart == {}:
                print("There is no item in the cart")
            else:
                print(cart)
        elif display_menu == 2:
            input_item_name = input("Enter the name of the item")

            if input_item_name in cart:
                print(cart[input_item_name])
            elif cart == {}:
                print("There is no items in the cart")
            else:
                print("The entered contact not in the cart")
        else:
            print("You have entered a wrong input")

    elif menu == 2:
        item_name = input("Enter the item name")
        display_name = item_name
        display_name = {}
        item_quantity = int(input("Enter the quantity"))
        item_price = int(input("Enter the price"))

        display_name["Quantity"]= item_quantity
        display_name["Price"] = item_price
        cart[item_name] = display_name
        print(cart)

    elif menu == 3:
    
        delete_item = input("Enter the name of the item to be deleted")
        if delete_item in cart:
            cart.pop(delete_item)
            print(cart)
        else:
            print("The entered name is not in the cart")

    elif menu == 4:
            
            update_name = input("Enter the name of the item")
            if update_name in cart:
                update_key = int(input("""Please select from the below list to update
                                       1.Item Name
                                       2.Quantity
                                       3.Price"""))
                if update_key == 1:
                    new_name = input("Enter the new item name")
                    cart[new_name] = cart.pop(update_name)
                    print(cart)

                elif update_key== 2:
                    update_quantity = int(input("Please enter the quantity"))
                    cart[update_name]["Quantity"] = update_quantity
                    print(cart)

                elif update_key == 3:
                    update_price =int(input("Enter the updated price"))
                    cart[update_name]["Price"] = update_price
                    print(cart)
                else:
                    print("Please enter a valid option")

            else:
                print("The entered item not in the cart")

    elif menu == 5:
        exit()
    else:
        print("Please enter a valid input")



