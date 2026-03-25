#Library management system
#Necessary User Options: Book search by author/book, borrow/return function, means of checking book status+overdue fines, addition of books and members

#Necessary functions: bookSearch(searchTerm), bookBorrow(book), bookReturn(book), logIn(password), signUp(), bookStatuses(), addBook()
import os

user=''

class Book:
    def __init__(self, name, author, availability, borrower):
        self.name = name
        self.author = author
        self.availability = availability
        self.borrower = borrower

    def __str__(self):
        return f"{self.name}:{self.author}:{self.availability}:{self.borrower}"

def bookSearch():
    global user
    print('Please enter the name of a book or author')
    searchTerm=input()
    books=open('books.txt','r')
    content=books.readlines()
    results=[]
    #Read each line and get all the attributes of the book
    for x in range(len(content)):
        item=content[x]
        item=item[:-1]
        idx1=item.find(':')
        idx2=item.find(':',idx1+1)
        idx3=item.find(':',idx2+1)
        name=item[:idx1]
        author=item[idx1+1:idx2]
        borrowed=item[idx2+1:idx3]
        borrower=item[idx3+1:]
        data=[]
        data.append(name)
        data.append(author)
        data.append(borrowed)
        data.append(borrower)
        if searchTerm==name:
            results.append(data)
            break
        elif searchTerm==author:
            results.append(data)
    print(results)
    if len(results)==0:
        print('Book/author not found. Please try again')
        bookSearch() 
    else:
        print(len(results),'results found.')

        for x in range(len(results)):
            print(results[x][0],'by',results[x][1])
            if results[x][2]=='N':
                print('Status: Available')
            else:
                print('Status: Borrowed')
                if user=='admin':
                    print('Borrower:',results[x][3])
    if len(results)==1:
        if results[0][2]=='N':
            print('Would you like to borrow this book? (Y)')
            if input()=='Y':
                bookBorrow(results[0])
            else:
                print('Returning to homescreen...')
                homePage()
        else:
            input('Press enter to go back.')
            homePage()
    else:
        print('Please type the name of a book you want to borrow, or "home" to return to the homescreen.')
        while True:
            inp=input().lower()
            if inp=='home':
                homePage()
            else:
                found=0
                for x in range(len(results)):
                    if results[x-1][0]==inp:
                        found=1
                        break
                if found==1:
                    if results[x-1][2]=='N':
                        break
                    else:
                        print('This book is already being borrowed.')
                else:
                    print('No book found. Please try again')
        bookBorrow(results[x-1])  
        

def bookBorrow(book):
    global line,user
    line=37707
    #First, identify what line of "books.txt" the book is on
    books=open('books.txt','r')
    for x in range(100):
        content=books.readline()
        idx1=content.find(':')
        name=content[:idx1]
        if name==book[0]:
            line=x
            break
    print('Book found on line',line+1)
    books.close()
    books=open('books.txt','r')
    wholeFile=books.readlines()
    books.close()
    books=open('books.txt','w')
    changeItem=wholeFile[line]
    colon1=content.find(':')
    colon2=content.find(':',colon1+1)
    colon3=content.find(':',colon2+1)
    unchangedElement=changeItem[:colon2]
    changedElement=(':Y:'+user+'\n')
    replaceElement=unchangedElement+changedElement
    #write to the text file:
    wholeFile[line]=replaceElement
    for x in range(len(wholeFile)-1):
        item=wholeFile[x]
        books.write(item)
    books.write(wholeFile[-1])
    books.close()
    print('Book borrowed!')
    print('To return this book, simply type "return" and select it from your borrowed books.')
    homePage()

def bookReturn():
    #Get all books borrowed by a user:
    global user
    borrowedBooks=[]
    books=open('books.txt','r')
    wholeFile=books.readlines()
    for x in range(len(wholeFile)):
        content=wholeFile[x]
        colon1=content.find(':')
        colon2=content.find(':',colon1+1)
        colon3=content.find(':',colon2+1)
        borrower=content[colon3+1:]
        if borrower==user or borrower==user+'\n':
            borrowedBooks.append(content[:-1])
    if len(borrowedBooks)==0:
        print('You are not borrowing any books. Type "search" to find a book to borrow.')
        homePage()
    else:
        print('You are borrowing:')
        for x in range(len(borrowedBooks)):
            item=borrowedBooks[x]
            colon1=item.find(':')
            colon2=item.find(':',colon1+1)
            colon3=item.find(':',colon2+1)
            print(str(x+1)+':'+item[:colon1],'by',item[colon1+1:colon2])
        print('Please type the number corresponding to the book you want to return, or "exit" to return to the homescreen.')
        inp=input()
        if input=='exit':
            homePage()
        else:
            goodInputs=[]
            for x in range(len(borrowedBooks)):
                goodInputs.append(str(x+1))
            if inp in goodInputs:
                bookLine=int(inp)-1
                bookData=borrowedBooks[bookLine]
                colon1=bookData.find(':')
                colon2=bookData.find(':',colon1+1)
                colon3=bookData.find(':',colon2+1)
                unchangedElement=bookData[:colon2]
                changedElement=':N:blank\n'
                replaceElement=unchangedElement+changedElement
                books=open('books.txt','r')
                for x in range(100):
                    content=books.readline()
                    idx1=content.find(':')
                    name=content[:idx1]
                    if name==bookData[:colon1]:
                        line=x
                        break
                books.close()
                books=open('books.txt','w')
                wholeFile[line]=replaceElement
                for x in range(len(wholeFile)-1):
                    item=wholeFile[x]
                    books.write(item)
                books.write(wholeFile[-1])
                books.close()
                print('Book successfully returned!')
                homePage()
            else:
                print('Invalid. Returning to homescreen...')
                homePage()
            
def logIn():
    global user
    os.system('cls')
    print('Please enter your username.')
    u=input('')
    print('Please enter your password.')
    p=input('')
    txtFile=open("users.txt","r")
    content=txtFile.readlines()
    #To find the user:
    for x in range(len(content)):
        fulldata=content[x]
        fulldata=fulldata[:-1]
        idx=fulldata.find(':')
        name=fulldata[:idx]
        if u==name:
            print('User Found')
            userfound=1
            if x!=len(content)-1:
                p+='|'
            break
        elif x==len(content)-1:
            print('User not found. Press enter to try again.')
            input('')
            userfound=0
    txtFile.close()
    if userfound==1:
        passwd=fulldata[idx+1:]
        if passwd==p:
            print('Login successful!')
            loggedIn=1
            user=u
        else:
            print('Incorrect password. Press enter to try again.')
            input()
            logIn()
    else:
        logIn()
#When a user and password are entered, this should record that this is the user being used (assuming correct password entered).

def signUp():
    global user
    print('Please enter a username.')
    u=input('')
    if len(u)>=5:
        txtFile=open('users.txt','r')
        content=txtFile.readlines()
        for x in range(len(content)):
            fulldata=content[x]
            fulldata=fulldata[:-1]
            idx=fulldata.find(':')
            name=fulldata[:idx]
            if u==name:
                print('This user already exists.')
                userfound=1
                break
            elif x==len(content)-1:
                userfound=0
        txtFile.close()
        if userfound==1:
            signUp()
        else:
            txtFile=open('users.txt','a')
            while True:
                print('Please enter a password.')
                p=input()
                if len(p)>=8:
                    break
                else:
                    print('Password must be 8 characters or longer.')
            newData=('\n'+u+':'+p+'|')
            txtFile.write(newData)
            txtFile.close()
            print('User created!')
            user=u
    else:
        print('Username must be 5 characters or longer')
        signUp()
        
    #When a user accessers this function, they should be prompted to enter a username and password with basic features like a character length checker. If the username already exists, it should prompt the user to re-enter another username.

def bookStatuses():
    pass
    #This should give a list of every borrowed book globally, with due dates and fines attached. Fine is 5p per day overdue

def addBook():
    print('What is the book called?')
    name=input()
    print('Who is the author?')
    auth=input()
    book=Book(name,auth,'N','blank')
    book=str(book)
    books=open('books.txt','a')
    books.write(book)
    books.close()
    print('Book added successfully.')
    homePage()
    #This should allow a user with admin access to add a book with all necessary data to the library.

def homePage():
    goodTerms=['search','return','status','exit','test']
    print('Welcome',user+'.')
    print('Please type one of the following:')
    print('"search" to search for a book')
    print('"return" to return a book')
    print('"status" to see the statuses on borrowed books')
    if user=='admin':
        goodTerms.append('add')
        print('"add" to add a new book to the database')
    print('"exit" to sign out of your account')
    while True:
        term=input().lower()
        if term in goodTerms:
            break
        else:
            print('Invalid input.')
    if term=='search':
        bookSearch()
    if term=='return':
        bookReturn()
    if term=='status':
        bookStatuses()
    if term=='add':
        addBook()
    if term=='exit':
        print('Logging out...')
        startUp()
    if term=='test':
        bookBorrow(['the best bean', 'bean eater 44', 'N', 'blank'])

def startUp():
    os.system('clear')
    print("***Welcome to the Library Management System***")
    print("***Would you like to log in (l), or sign up (s)?")

    inp=input('')

    while inp != 's' and inp != 'l':
        print('Invalid. Please enter "l" to log in, or "s" to sign up.')
        inp=input().lower()
        
    if inp =='s':
        signUp()
    if inp =='l':
        logIn()

    homePage()
    
startUp()