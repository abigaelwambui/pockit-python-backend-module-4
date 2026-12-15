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

            if response == "1":
                email = input("Please enter your email: ")
                password = input("Please enter your Password: ")

            elif response == "2":
                email = input("Please enter your email: ")
                password = input("Please enter your Password: ")    

            else:
                print("Invalid choice. Please try again.")           

        print("1. Add your store")
        print("2. Add a product to your store")
        print("3. Add a discount to your store")
        print("4. View the products in your store")
        print("5. Update your store")
        print("6. Exit")
        choice = input("Enter your choice(1 - 6): ")

        try:
            if choice == "1":
                print("Please fill in your store details below.")

                while True:
                    try: 
                        name = input("Enter your store name: ")
                        validation.validate_input(name)
                        break

                    except ValueError as e:
                        print(e)
                
                while True:
                    try:
                        type = input("Please enter your store type: ")
                        validation.validate_input(type)
                        validation.validate_store_type(type)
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
    
                utils.add_store(name, type, image_url, website)

            elif choice == "2":
                print("Please fill in the product details below.")

                while True:
                    try:
                        name = input("Please enter the name of the product: ")
                        validation.validate_input(name)
                        break
                    except ValueError as e:
                        print(e)


               
            elif choice == "6":
                print("Exiting Pockiting, welcome again.")
                break
            else:
                print("Invalid choice. Please try again.")

        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
            

                