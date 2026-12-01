scores = (input('Enter your scores').split())
print('your score is', scores)

store = []
for x in scores:    
    # here x is variable which stores for conversion(str to int) one index element at a time.
    store.append(int(x))
# y is another variable which store converted (str to int) which compares with condition.
for y in store:        
 if y>=90:
    print('your grade is A')
 elif  80<=y<=89:
      print('your grade is B')
 elif 70<=y<=79:
     print('your grade is C')
        
 elif 60<=y<=69:
    print('your grade is D')
 else:
    print('your grade is F')

