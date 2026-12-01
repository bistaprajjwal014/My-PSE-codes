
books = []
def add_title():
    tit = input('enter book title to add')
    auth = input('enter author of book')

    book = {
        "title":tit,
        "author":auth
    } 
    books.append(book)
    print('book added sucessfully')



def remove_title():
   tit = input('enter book title you want to remove')
   auth = input('enter book author you want to remove')

   book = {
      "title":tit,
      "author":auth
   }
   if book in books:
     books.remove(book)
     print('Book removed successfully')
   else:
    print('Book not found')

def search_book():
    tit = input('enter  book title to search')
    auth = input('enter book author to search')
    book = {
          "title":tit,
          "author":auth
    }
    for book in books:
       if  book["title"]== tit and book["author"] == auth:
        print('book found')
    else:
         print('no match')

    
    

choice= 0 
while choice != 'exit':
      
 choice = input('Enter add, remove or search: ').lower()

 if choice == 'add':
        add_title()
        
 elif choice == 'remove':
        remove_title()

 elif choice == 'search':
        search_book()
 elif choice == 'exit':
        print('good bye')
 else:
        print('Invalid choice')

    