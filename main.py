def main():
    while True:
        print("Welcome to Pockit! Please choose an option below")
        print("1. Add your store")
        print("2. Add a product to your store")
        print("3. Add a voucher to your store")
        print("4. View the products in your store")
        print("5. Update your store")
        print("6. Remove a product")
        print("7. Exit")
        choice = input("Enter your choice(1 - 7): ")

        try:
            if choice == "1":
                None
            elif choice == "7":
                print("Exiting Pockiting, welcome again.")
                break
            else:
                print("Invalid choice. Please try again.")

        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
            

                