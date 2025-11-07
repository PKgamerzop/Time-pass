sequence = ['1', None, '3', '4', None, '6', '7', '8', None, '10']

print("Original Sequence: ", sequence)

filled_seq = []

for num in sequence:
    if num == None:
        filled_seq.append('0')
    else:
        filled_seq.append(num)

print("After filling missing values: ", filled_seq)

#removing
print("\nRemoving the elements\n")

num_to_remove = input("Enter the elements to remove (Seperated by \'space\'): ").split()

removed_seq = []

for num in filled_seq:
    if num not in num_to_remove:
        removed_seq.append(num)

print("Sequence after removing elements: ", removed_seq)
print(removed_seq)
# Adding 
print("\nAdding Elements \n")
num_to_add = input("Enter the elements to add   +- (Speretated by \'space\'): ").split()

added_seq = filled_seq + num_to_add

print("Sequence after adding the elements: ", added_seq)