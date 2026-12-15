from pockit_manager import utils

def main():
    while True:
        print("Welcome to Pockit! Please choose an option below")
        print("1. Add your store")
        print("2. Add a product to your store")
        print("3. Add a discount to your store")
        print("4. View the products in your store")
        print("5. Update your store")
        print("6. Exit")
        choice = input("Enter your choice(1 - 7): ")

        try:
            if choice == "1":
                print("Please fill in your store details below.")
                name = input("Enter your store name: ")
                type = input("Please enter your store type: ")
                image_url = input("Please enter your store's image url: ")
                website = input("Please enter your store's website: ")
                utils.add_store(name, type, image_url, website)
               
            elif choice == "6":
                print("Exiting Pockiting, welcome again.")
                break
            else:
                print("Invalid choice. Please try again.")

        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
            

                