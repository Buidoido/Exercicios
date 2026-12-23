greater_weight = 0
g_name = ''
lower_weight = 0
l_name = ''
for c in range(1, 6):
    name = input("Enter an person's name: ")
    weight = float(input('Enter the weight: '))
    if c == 1:
        greater_weight = weight
        lower_weight = weight
        g_name = name
        l_name = name
    else:
        if weight > greater_weight:
            greater_weight = weight
            g_name = name
        if weight < lower_weight:
            lower_weight = weight
            l_name = name
print(f'the greater weight is {g_name} weight: {greater_weight} and lower weight is {l_name} weight: {lower_weight}.')
