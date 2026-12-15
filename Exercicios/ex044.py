from time import sleep
customer_name = input('Enter the customer name: ')
product = float(input('Enter a product value: '))
print('MENU')
print('1 = Cash/check : 10% discount.')
print('2 = Card : 5% discount.')
print('3 = 2x installments on the card: normal price.')
print('4 = 3x or more on the card: 20% interest rate.')
select = int(input('Select the payment option: '))
print('Calculating')
sleep(0.5)
print('checking installment amounts')
sleep(1)
if select == 1 :
    print(f'Hello {customer_name}, you only pay ${product-(product*0.10):.2f} with a 10% discount')
elif select == 2 :
    print(f'Hello {customer_name}, you receive a 5% discount, you only pay ${product-(product*0.05):.2f}.')
elif select == 3 :
    installments_1 = int(input('How many installments-up to two: '))
    print(f'Hello {customer_name}, you will pay the regular price in:{installments_1}x of ${product/installments_1:.2f}.')
else :
    value = ((product*0.20)+product)
    installments_2 = int(input('How many installments will you want starting from 3: '))
    if installments_2 >= 3:
     print(f'Hello {customer_name}, you will pay in {installments_2}x of ${value/installments_2} with 20% interest rate.')
    else :
        print('select the correct number of installments!!')