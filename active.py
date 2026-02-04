set1 = set(input("Enter elements of first set separated by spaces: ").split())
set2 = set(input("Enter elements of second set separated by spaces: ").split())

sym_diff = set1.symmetric_difference(set2)

print("Symmetric difference is:", sym_diff)
