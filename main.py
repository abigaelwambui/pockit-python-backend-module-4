from pockit_manager import utils
from pockit_manager import validation
from data.db_logic import load_stores_and_products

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
    print("\nPlease register your account")
    while True:
        try:
            email = get_validated_input("Please enter your email: ", validation.validate_email)
            password = get_validated_input("Please enter your password: ", validation.validate_password)
            utils.add_admin(email, password)
            print("Account registered successfully!")

            return True
        except ValueError as e:
            print(e)

#Admin login
def login_admin():
    print("\nPlease enter your login details")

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
    print("\nPlease fill in your store details below.")

    name = get_validated_input("Enter your store name: ", validation.validate_input,  validation.store_does_not_exist)
    store_type = get_validated_input("Please enter your store type: ", validation.validate_input, validation.validate_store_type)
    image_url = get_validated_input("Please enter your store's image url: ", validation.validate_input, validation.validate_url)
    website = get_validated_input("Please enter your store's website: ", validation.validate_input, validation.validate_url)

    utils.add_store(name, store_type, image_url, website)


#Add product
def add_your_product(store_name):
    print("\nPlease fill in the product details below.")

    name = get_validated_input("Please enter the name of the product: ", validation.validate_input)
    brand = get_validated_input("Please enter the product brand: ", validation.validate_input)
    category = get_validated_input("Please enter the product category: ", validation.validate_input, validation.validate_category)
    size = get_validated_input("Please enter product size: ", validation.validate_input)
    barcode = get_validated_input("Please enter the product barcode: ", validation.validate_input, validation.validate_barcode)
    image_url = get_validated_input("Please enter image_url: ", validation.validate_input, validation.validate_url)
    price = get_validated_input("Please enter product price: ", validation.validate_input, validation.validate_price)


    utils.add_product(store_name, name, brand, category, size, barcode, image_url, price)
    

#add a discount
def add_discount(store_name):
    print("\nChoose discount type below.")
    print("1. Voucher")
    print("2. Coupon")
    disc_choice = input("Enter choice(1 or 2): ")

    if disc_choice == "1":
        print("\nFill in voucher details.")

        voucher_code = get_validated_input("Enter voucher code: ", validation.validate_input)
        voucher_value = get_validated_input("Enter discount value: ", validation.validate_input, validation.validate_price)
        voucher_expiry_date = get_validated_input("Enter expiry date: ", validation.validate_input, validation.validate_last_checked)
        description = get_validated_input("Enter voucher description: ", validation.validate_input)
        redemption_method = get_validated_input("Enter redemption method: ", validation.validate_input)
        
        utils.add_voucher(store_name, voucher_code, voucher_value, voucher_expiry_date, description, redemption_method)        
    elif disc_choice == "2":

        print("\nFill in coupon details.")

        code = get_validated_input("Enter coupon code: ", validation.validate_input)
        value = get_validated_input("Enter discount vale: ", validation.validate_input, validation.validate_price)
        expiry_date = get_validated_input("Enter expiry date: ", validation.validate_input, validation.validate_last_checked)
        minimum_spend = get_validated_input("Enter the minimum amount to spend: ", validation.validate_input, validation.validate_price)
    
        utils.add_coupon(store_name, code, value, expiry_date, minimum_spend)  


#update product
def update_your_product(store_name):
    print("\nAdd a discount to the products.")

    product_name = get_validated_input("Enter product name: ", validation.validate_input)
    product_brand = get_validated_input("Enter product brand: ", validation.validate_input)
    new_price = get_validated_input("Enter the new price: ", validation.validate_input, validation.validate_price)
    discount_amount = get_validated_input("Enter discount amount: ", validation.validate_input)

    utils.update_product(store_name, product_name, product_brand, new_price, discount_amount)


#update store
def update_store():
    
    store_name = get_validated_input("\nEnter store name: ", validation.validate_input, validation.store_exists)

    while True:
        print("\nChoose what you want to update")
        print("1. Add a product to your store")
        print("2. Add a discount to your store")
        print("3. Update product")
        print("4. Back")

        choice = get_validated_input("Enter  choice(1 - 4): ", validation.validate_input)
        try:

            if choice == "1":
                add_your_product(store_name)
            elif choice == "2":
                add_discount(store_name)
            elif choice == "3":
                update_your_product(store_name)
            elif choice == "4":
                print("Exiting programme")
                break
            else:
                print("Invalid choice, please choose from 1 - 4")

        except ValueError as e:
            print(e)


#admin menu
def admin_menu():
    while True:
        print("\nPick an action below")
        print("1. Add your store")
        print("2. Update your store")
        print("3. Back")

        choice = get_validated_input("Enter your choice (1 - 3): ")

        try:
            if choice == "1":
                add_your_store()
            elif choice == "2":
                update_store()
            elif choice == "3":
                print("Exiting admin menu")
                break
            else:
                print ("Invalid choice. Try again")
        except ValueError as e:
            print(e)

def browse_store():
    store = get_validated_input("\nEnter the store name: ", validation.validate_input, validation.store_exists)

    print("1. Store products")
    print("2. Store vouchers")
    print("3. Store coupons")

    store_choice = get_validated_input("Enter your choice (1 - 3): ", validation.validate_input)

    try:
        if store_choice == "1":
            utils.display_store_products(store)
        elif store_choice == "2":
            utils.display_store_vouchers(store)
        elif store_choice == "3":
            utils.display_store_coupons(store)
        else:
            print("Invalid choice try again.")
    except ValueError as e:
        print(e)

#Customer menu
def customer_menu():
    print("\nWelcome to Pockit, what would you like to do?")
    print("1. View all stores")
    print("2. View all products")
    print("3. Search for a store")
    print("4. Search for a product and Compare Prices")
    print("5. Back")

    choice = get_validated_input("Enter your choice (1 - 5): ", validation.validate_input)

    try:
        if choice == "1":
            utils.display_stores()
        elif choice == "2":
            utils.display_products()
        elif choice == "3":
            browse_store()
        elif choice == "4":
            product_name = get_validated_input("Enter product name: ", validation.validate_input)
            utils.display_product(product_name)
        elif choice == "5":
            print("Exiting Pockit. Welcome again")
            return
        else:
            print("Invalid choice. Try again")
        
    except ValueError as e:
        print (e)    



def main():
    load_stores_and_products()
    while True:
            print("\nWelcome to Pockit! Please choose an option below")
            print("1. Admin")
            print("2. Customer")
            print("3. Exit")
            answer = input("Enter your choice (1 - 3): ")

            if answer == "1":
                print("\n1. Register your account.")
                print("2. Login")
                response = input("Enter your choice(1 or 2): ")

                try:
                    if response == "1":
                        register_admin()
                        admin_menu()
                    elif response == "2":
                        login_admin()
                        admin_menu()
                    else:
                        print("\nInvalid choice. Try again.")
                    
                except ValueError as e:
                    print(e) 

            elif answer == "2":
                customer_menu()

            elif answer == "3":
                print("\nExiting Pockit. Welcome again")
                break

if __name__ == "__main__":
    main()                       

                