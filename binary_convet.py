def is_binary_convertable(n, num_bits):
    # Check if the number can be represented in the given number of bits
    k = ""
    for i in range(num_bits-1):
        k += str(n % 2)
        n = n // 2
    if n != 0 or num_bits <= 1:
        return False
    return True


def negative_binary_conversion(num, num_bits):
    # Convert a positive integer to its negative binary representation
    n = num
    k = []

    # Get binary representation of the number exept the sign bit
    for i in range(num_bits-1):
        k += str(n % 2)
        n = n // 2
    k = k[::-1]

    # Reverse bits (0 to 1 and 1 to 0) ecxept the sign bit
    k = "".join('1' if c == '0' else '0' for c in k)

    # Add 1 to the reversed bits
    k = list(k)
    k = k[::-1]
    carry = 1
    for i in range(len(k)):
        if k[i] == '0':
            if carry == 1:
                k[i] = '1'
                carry = 0
        else:
            if carry == 1:
                k[i] = '0'
                carry = 1
    k = k[::-1]
    
    # Add the sign bit '1' for negative representation and print the result
    print(f"the representation of {-abs(num)} in binary is ",'1' + ''.join(k), end='')



def main():
    number = abs(int(input("Enter a decimal number: ")))
    bits = int(input("Enter the number of bits for negative binary representation: "))
    try:
        if is_binary_convertable(number, bits):        
            print("Binary representation: ", end='')
            negative_binary_conversion(number, bits)
            print()
        else:
            print(f"Cannot represent {-abs(number)} in {bits} bits.")
    except Exception as e:
        print("An error occurred:", e)
    

if __name__ == "__main__":
    main()