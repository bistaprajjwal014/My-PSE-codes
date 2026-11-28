projectname= input('Enter project name: ')
bug_id = int(input('Enter bug id '))
bug_description = input('Enter bug description ')
severity= int(input('Enter severity score: '))
hours = int(input('Enter estimated hours to fix bugs:  '))
rate = int(input('Enter developers hourly rate: '))
repo = (input('Is the bug reproducible: '))

#if repo=="yes":
 #  print('true')
#else:
#   print('false')

fixing_cost= hours*rate
testing_time= 0.25*hours
testing_cost= testing_time*rate
total= fixing_cost + testing_cost
print('The total cost to fix bug is ',total)

if severity>=4:
    print('The bug is critical')
elif hours>8:
    print('the bug is critical')
elif total>1000:
    print('the bug is critical')
elif repo==True:
    print('bug is critical') 
else:
    print('bug is not critical')