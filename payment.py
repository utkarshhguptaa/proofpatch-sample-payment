
def calculate_total(subtotal, discount):
    final_amount = max(0, subtotal - discount)
    return final_amount


subtotal = 500
discount = 100

result = calculate_total(subtotal, discount)

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Final Payable Amount:", result)
