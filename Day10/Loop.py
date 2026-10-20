# Using for loop on list
numbers = [0,1,2,3,34,5,6];
for number in numbers:
    print(number);

# Loop on string

language = 'Python';
for letter in language:
    print(letter);

# Break and continue

for number in numbers:
    print(number);
    if(number == 3):
        break;


# Range Function -> it return a list of numbers. it takes three parameters: starting ending and increment

lst = list(range(1,12,3));
print(lst);

person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)


rows = 7;
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()