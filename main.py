from pockit_manager import utils, validation

def get_validated_input(prompt, *validators):
    while True:
        try:
            user_input = input(prompt)

            for validator in validators:
                validator(user_input)

            return user_input
        except ValueError as e:
            print (e)

#Admin registration
def register_admin():
    print("Please register your account")

    email = get_validated_input("Please enter your email: ", validation.validate_email(email))
    password = get_validated_input("Please enter your password: ", validation.validate_password(password))
    utils.add_admin(email, password)
    print("Account registered successfully!")

    return True

#Admin login
def login_admin():
    print("Please enter your login details")

    while True:
        try:
            email = input("Please enter your email: ")
            password = input("Please enter your Password: ")    
            validation.authenticate_user(email, password) #authenticate admin details

            print("Welcome back!")
            return True

        except ValueError as e:
            print(e)        
        
#Add a store
def add_your_store():
    print("Please fill in your store details below.")

    name = get_validated_input("Enter your store name: ", validation.validate_input(name),  validation.store_exists(name))
    store_type = get_validated_input("Please enter your store type: ", validation.validate_input(store_type), validation.validate_store_type(store_type))
    image_url = get_validated_input("Please enter your store's image url: ", validation.validate_input(image_url), validation.validate_url(image_url))
    website = get_validated_input("Please enter your store's website: ", validation.validate_input(website), validation.validate_url(website))

    utils.add_store(name, store_type, image_url, website)


#Add product
def add_your_product(store_name):
    print("Please fill in the product details below.")

    name = get_validated_input("Please enter the name of the product: ", validation.validate_input(name))
    brand = get_validated_input("Please enter the product brand: ", validation.validate_input(brand))
    category = get_validated_input("Please enter the product category: ", validation.validate_input(category), validation.validate_category(category))
    size = get_validated_input("Please enter product size: ", validation.validate_input(size))
    barcode = get_validated_input("Please enter the product barcode: ", validation.validate_input(barcode), validation.validate_barcode(barcode))
    image_url = get_validated_input("Please enter image_url: ", validation.validate_input(image_url), validation.validate_url(image_url))
    price = get_validated_input("Please enter product price: ", validation.validate_input(price), validation.validate_price(price))
    last_checked = get_validated_input("Last checked: ", validation.validate_input(last_checked), validation.validate_last_checked(last_checked))

    utils.add_product(store_name, name, brand, category, size, barcode, image_url, price, last_checked)
    

#add a discount
def add_discount(store_name):
    print("Choose discount type below.")
    print("1. Voucher")
    print("2. Coupon")
    disc_choice = input("Enter choice(1 or 2): ")

    if disc_choice == "1":
        print("Fill in voucher details.")

        voucher_code = get_validated_input("Enter voucher code: ", validation.validate_input(voucher_code))
        voucher_value = get_validated_input("Enter discount value: ", validation.validate_input(voucher_value))
        voucher_expiry_date = get_validated_input("Enter expiry date: ", validation.validate_input(voucher_expiry_date), validation.validate_last_checked(expiry_date))
        description = get_validated_input("Enter voucher description: ", validation.validate_input(description))
        redemption_method = get_validated_input("Enter redemption method: ", validation.validate_input(redemption_method))
        
        utils.add_voucher(store_name, voucher_code, voucher_value, voucher_expiry_date, description, redemption_method)        
    elif disc_choice == "2":

        print("Fill in voucher details.")

        code = get_validated_input("Enter voucher code: ", validation.validate_input(code))
        value = get_validated_input("Enter discount vale: ", validation.validate_input(value))
        expiry_date = get_validated_input("Enter expiry date: ", validation.validate_input(expiry_date), validation.validate_last_checked(expiry_date))
        minimum_spend = get_validated_input("Enter the minimum amount to spend: ", validation.validate_input(minimum_spend))
    
        utils.add_coupon(store_name, code, value, expiry_date, minimum_spend)  


#update product
def update_product(store_name):
    print("Add a discount to the products.")

    product_name = get_validated_input("Enter product name: ", validation.validate_input(product_name))
    new_price = get_validated_input("Enter the new price: ", validation.validate_input(product_name), validation.validate_price(new_price))
    discount_amount = get_validated_input("Enter discount amount: ", validation.validate_input(product_name))

    utils.update_product(store_name, product_name, new_price, discount_amount)


def update_store():
        store_name = get_validated_input("Enter store name: ", validation.validate_input(store_name))
        print("Choose what you want to update")
        print("1. Add a product to your store")
        print("2. Add a discount to your store")
        print("3. Update product")
        print("4. Exit")

        choice = get_validated_input("Enter  choice(1 - 4): ", validation.validate_input(choice))
        try:

            if choice == "1":
                add_your_product(store_name)
            elif choice == "2":
                add_discount(store_name)
            elif choice == "3":
                update_product(store_name)
            elif choice == "5":
                print("Exiting programme")
                exit()
            else:
                raise ValueError("Invalid choice, please choose from 1 - 4")

        except ValueError as e:
            print(e)



        

    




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

                            print("Account registered successfully!")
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
                                store_type = input("Please enter your store type: ")
                                validation.validate_input(store_type)
                                validation.validate_store_type(store_type) #Check if store type exists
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
            
                        utils.add_store(name, store_type, image_url, website) #save store to data base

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
                                product_name = input("Enter product name: ")
                                validation.validate_input(product_name)

                                new_price = input("Enter the new price: ")
                                validation.validate_input(new_price)

                                discount_amount = input("Enter discount amount: ")
                                validation.validate_input(discount_amount)

                                utils.update_product(product_name, new_price, discount_amount)
                                break
                            
                            except ValueError as e:
                                print(e)

                    elif choice == "5":
                        print("Exiting Pockiting, welcome again.")
                        break
                    else:
                        print("Invalid choice. Please try again.")

                except ValueError as e:
                    print(f"Error: {e}")

if __name__ == "__main__":
    main()
            

                