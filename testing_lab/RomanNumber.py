def convert_to_roman(num):
    val = [
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
    ]
    syms = [
        "M", "CM", "D", "CD",
        "C", "XC", "L", "XL",
        "X", "IX", "V", "IV",
        "I"
    ]
    roman_num = ''
    i = 0
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syms[i]
            num -= val[i]
        i += 1
    return roman_num
if __name__ == "__main__":
    while True:
        try:
            num = int(input("Enter a number to convert to Roman numeral: "))
            if num <= 0 or num > 3999:
                print("Please enter a positive integer between 1 and 3999.")
                continue
            roman_numeral = convert_to_roman(num)
            print(f"The Roman numeral for {num} is {roman_numeral}.")
            
        except ValueError:
            print("Invalid input. Please enter a valid integer.")