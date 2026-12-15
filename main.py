from pockit_manager import utils, validation

def main():
    while True:
        print("Welcome to Pockit! Please choose an option below")
        print("1. Admin")
        print("2. Customer")
        answer = input("Enter your choice (1/2): ")

        if answer == "1":
            print("1. Register your account.")
            print("2. Login")
            response = input("Enter your choice(1 or 2): ")

            #Register account
            if response == "1":
                while True:
                    try:
                        email = input("Please enter your email: ")
                        password = input("Please enter your Password: ")
                        validation.validate_email(email) #validate the user email
                        validation.validate_password(password) #validate the user's password
                        utils.add_admin(email, password) #save the admin to the server

                        print("Successful Login!")
                        break

                    except ValueError as e:
                        print(e)
            
            #Login to Pockit
            elif response == "2":
                while True:
                    try:
                        email = input("Please enter your email: ")
                        password = input("Please enter your Password: ")    
                        validation.authenticate_user(email, password) #authenticate admin details

                        print("Welcome back!")
                        break

                    except ValueError as e:
                        print(e)

            else:
                print("Invalid choice. Please try again.")  


            #Choose an action after successful log in or registration                 
            print("Pick an action below")
            print("1. Add your store")
            print("2. Add a product to your store")
            print("3. Add a discount to your store")
            print("4. Update your store")
            print("5. Exit")
            choice = input("Enter your choice(1 - 5): ")

            try:
                if choice == "1":
                    print("Please fill in your store details below.")

                    while True:
                        try: 
                            name = input("Enter your store name: ")
                            validation.validate_input(name)
                            validation.store_exists(name)
                            break

                        except ValueError as e:
                            print(e)
                    
                    while True:
                        try:
                            type = input("Please enter your store type: ")
                            validation.validate_input(type)
                            validation.validate_store_type(type) #Check if store type exists
                            break
                        except ValueError as e:
                            print (e)

                    while True:
                        try:
                            image_url = input("Please enter your store's image url: ")
                            validation.validate_input(image_url)
                            validation.validate_url(image_url)
                            break
                        except ValueError as e:
                            print (e)
                            
                    while True:
                        try:
                            image_url = input("Please enter your store's image url: ")
                            validation.validate_input(image_url)
                            validation.validate_url(image_url)
                            break
                        except ValueError as e:
                            print (e)
                            
                    while True:
                        try:
                            website = input("Please enter your store's website: ")
                            validation.validate_input(website)
                            validation.validate_url(website)
                            break
                        except ValueError as e:
                            print (e)
        
                    utils.add_store(name, type, image_url, website) #save store to data base

                elif choice == "2":
                    print("Please fill in the product details below.")

                    while True:
                        try:
                            name = input("Please enter the name of the product: ")
                            validation.validate_input(name)
                            
                            break
                        except ValueError as e:
                            print(e)

                    while True:
                        try:
                            brand = input("Please enter the product brand: ")
                            validation.validate_input(brand)

                            break
                        except ValueError as e:
                            print(e)

                    while True:
                        try:
                            category = input("Please enter the product category: ")
                            validation.validate_input(category)
                            validation.validate_category(category)

                            break
                        except ValueError as e:
                            print(e)

                    while True:
                        try:
                            size = input("Please enter product size: ")
                            validation.validate_input(size)

                            break
                        except ValueError as e:
                            print(e)

                    while True:
                        try:
                            barcode = input("Please enter the product barcode: ")
                            validation.validate_input(barcode)
                            validation.validate_barcode(barcode)

                            break
                        except ValueError as e:
                            print(e)

                    while True:
                        try:
                            image_url = input("Please enter image_url: ")
                            validation.validate_input(image_url)
                            validation.validate_url(image_url)

                            break
                        except ValueError as e:
                            print(e)

                    while True:
                        try:
                            price = input("Please enter product price: ")
                            validation.validate_input(price)

                            break
                        except ValueError as e:
                            print(e)

                    while True:
                        try:
                            last_checked = input("Last checked: ")
                            validation.validate_input(last_checked)
                            validation.validate_last_checked(last_checked)

                            break
                        except ValueError as e:
                            print(e)

                    utils.add_product(name, brand, category, size, barcode, image_url, price, last_checked)

                elif choice == "3":
                    print("Choose discount type below.")
                    print("1. Voucher")
                    print("2. Coupon")
                    disc_choice = input("Enter choice(1 or 2): ")

                    if disc_choice == "1":
                        while True:
                            try:
                                print("Fill in voucher details.")
                                voucher_code = input("Enter voucher code: ")
                                validation.validate_input(voucher_code)

                                voucher_value = input("Enter discount vale: ")
                                validation.validate_input(voucher_value)

                                voucher_expiry_date = input("Enter expiry date: ")
                                validation.validate_input(voucher_expiry_date)

                                description = input("Enter voucher description: ")
                                validation.validate_input(description)

                                redemption_method = input("Enter redemption method: ")
                                validation.validate_input(redemption_method)

                                utils.add_voucher(voucher_code, voucher_value, voucher_expiry_date, description, redemption_method)

                                break
                            except ValueError as e:
                                print(e)
                    elif disc_choice == "2":
                        while True:
                            try:
                                print("Fill in voucher details.")
                                code = input("Enter voucher code: ")
                                validation.validate_input(code)

                                value = input("Enter discount vale: ")
                                validation.validate_input(value)

                                expiry_date = input("Enter expiry date: ")
                                validation.validate_input(expiry_date)

                                minimum_spend = input("Enter the minimum amount to spend: ")
                                validation.validate_input(minimum_spend)

                                utils.add_coupon(code, value, expiry_date, minimum_spend)

                                break
                            except ValueError as e:
                                print(e)                        
                elif choice == "4":
                    print("Add a discount to the products.")

                    while True:
                        try:
                            

                elif choice == "5":
                    print("Exiting Pockiting, welcome again.")
                    break
                else:
                    print("Invalid choice. Please try again.")

            except ValueError as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    main()
            

                