# ItemsInCart=0

# if ItemsInCart !=2:
#     #raise Exception("Items in the cart is not equal to 2")
#     pass # Commenting out the exception for demonstration purposes
# assert(ItemsInCart==2), "Items in the cart is not equal to 2"

try:
    with open("test1.txt","r") as file:
        content = file.read()
        print(content)
except Exception as e:
    print("File not found. Please check the file path and try again.")
    print(f"Error details: {e}")
finally:
    print("Execution completed.")