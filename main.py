def printPowerSet(set, set_size):
    power_set_size = 2**set_size
    outer = 0
    inner = 0
    for outer in range(0, power_set_size):
        for inner in range(0, set_size):
            if ((outer & (1 << inner)) > 0):
                print(set[inner], end=" ")
        print(" ")
size = int(input("Enter the size of the set: "))
set = []
print("Enter the elements of the set: ")
for i in range(0, size):
    n = int(input("enter no"))
    set.append(n)
printPowerSet(set, len(set))
