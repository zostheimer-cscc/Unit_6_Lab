"""
Program Name: Unit_6_Participation
Author: Zachary Ostheimer
Purpose:
The purpose of this program is to store grocery quantities 
as a dictionary and ask the user for input about thier shooping cart 
and then present the user with that information at the end.

Starter Code:
No starter code was used.

Date: 2026-02-22

"""

cart = {} #creates empty shopping cart dictionary
while True: #starts loop to repeat based on inputs
    user_input = input("Enter an item, type 'view' to see cart, or 'checkout' to exit: ")
    if user_input == "checkout":
        print("\nFinal Cart:")
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            for item in cart:
                print(item, "-", cart[item])
        print("\nThank you for shopping!")
        break
        #displays users final cart at checkout
    elif user_input == "view":
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            print("\nYour Cart:")
            for item in cart:
                print(item, "-", cart[item])
        print()
        # displays users cart if prompted
    else:
        quantity = int(input("Enter quantity: "))
        if user_input in cart:
            cart[user_input] = cart[user_input] + quantity #if item already exists add to it
        else:
            cart[user_input] = quantity #if item doesnt exist create dictionary for it
        print(user_input, "added to cart.\n")
        #adds items to users cart