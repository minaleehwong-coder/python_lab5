#PART 1

def is_valid_part(part):
    #check for leading zeros
    if len(part)>1:
        if part[0]=="0":
            return False

    #check if part is integer
    try:
        num=int(part)
    except ValueError:
        return False
    #check to make sure it is between 0 and 255
    if num>255 or num<0:
        return False
    else:
        return True

def is_valid_ip(ip):
    #split into list
    numlist=ip.split(".")

    #check if there are 4 numbers
    if len(numlist)!=4:
        return False

    #check if numbers are valid
    for num in numlist:
        if is_valid_part(num)==False:
            return False
    return True

#PART 2

def decimal_to_binary(n):
    quot=n//2
    remain=n%2

    # base case
    if n == 0:
        return '0'

    # recursive case. Build the string backwards
    if quot >0:
        return str(decimal_to_binary(quot))+str(remain)
    else:
        return '1'


def binary_to_decimal(b):
    plen=len(b)

    #base case
    if plen==0:
        return 0

    #going from left to right to convert binary to decimal
    #calculate the value of the digit based on length of number
    decnum = int(b[0]) * (2**(plen-1))

    #strip digit and calculate the rest of the number
    return decnum+binary_to_decimal(b[1:])

#PART 3

def ip_to_binary(ip):

    if is_valid_ip(ip) == False:
        return False

    numlist=ip.split(".")

    #couldn't use for loop or we would have an extra '.' in the ip address
    #since it was a valid ip, we know it only has four numbers
    ip_binary=decimal_to_binary(int(numlist[0]))+"."+decimal_to_binary(int(numlist[1]))+"."+decimal_to_binary(int(numlist[2]))+"."+decimal_to_binary(int(numlist[3]))
    return ip_binary

print(ip_to_binary("192.168.1.1"))  # "11000000.10101000.00000001.00000001"
print(ip_to_binary("255.255.255.0"))  # "11111111.11111111.11111111.00000000"
print(ip_to_binary("256.1.1.1"))  # "Invalid IP address"