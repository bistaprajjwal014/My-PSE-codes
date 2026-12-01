height = float(input('Enter your height in meters'))
weight = float(input('Enter your weight'))

bmi = weight/height**2

if bmi<18.5:
     print('you are under weight')
elif 18.5<=bmi<=24.9:
    print('your weight is normal')
elif 25<=bmi<=29.9:
    print('you are overweight')
elif bmi>=30:
    print('you are obese')

print('your bmi index is: ', bmi)

