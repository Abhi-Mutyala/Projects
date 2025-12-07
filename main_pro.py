import time_pro as tt

def book_add(s,dic,book_type,book_loc,stu_data):
    bname=input("Enter the name of the book")
    if bname in dic:
        dic[bname]+=1
    else:
        s.add(bname)
        dic[bname]=1
        t=input("Can you enter the type of the book")
        book_type[bname]=t
        loc=input("Enter the location of the book in the library:")
        book_loc[bname]=loc
        print("The book",bname,"was successfully added to the library")
        
        
def book_sea(s,dic,book_type,book_loc,stu_data):
    bname=input("Enter the name of the book:(please gie the name in the small letters")
    if bname in dic:
        if(dic[bname]!=0):
            print("The book was available in the library")
            print("The book was available in ",book_loc[bname])
            print("The book type was:",book_type[bname])
        else:
            print("The book was not available")
            
            
def book_rem(s,dic,book_type,book_loc,stu_data):
    bname=input("Enter the name of the book:")
    if bname in dic:
        s.remove(bname)
        del dic[bname]
        print("The book",bname,"was successfully removed")

#data=[book,issue_date,return_date]
def book_iss(s,dic,book_type,book_loc,stu_data):
    sname=input("please enter your name:")
    c=0
    if sname in stu_data:
        for i in stu_data[sname]:
            if(tt.cd>stu_data[sname][i][1]):
                book=i
                c=tt.cd-stu_data[sname][i][1]
            else:
                book=''
        if(book==''):
            b=input("Enter the book name")
            if b in dic:
                print("yes you can take the book")
                print("the book eas present in:",book_loc[b])
                print("the return date for book is :",tt.nd)
                stu_data[sname][b]=[tt.cd,tt.nd]
                print("your history is :",stu_data[sname])
            else:
                print("Sotty the book was not present")
        else:
            print("you have to pay the fine equivalent to the number of days:",c)
                  
    else:
        bname=input("Enter the name of the book:")
        if bname in dic:
            print("yes you can take the book")
            print("The book eas present in:",book_loc[bname])
            print("The date you submit the book is:",tt.nd)
            stu_data[sname][bname]=[tt.cd,tt.nd]
            print("Your total history is :",stu_data[sname])
        else:
            print("sorry the book was not present")
            
            
def book_retu(s,dic,book_type,book_loc,stu_data):
    sname=input("please Enter your name:")
    for i in stu_data[sname]:
        if(tt.cd>stu_data[sname][i][1]):
            book=i
            c=tt.cd-stu_data[sname][i][1]
        else:
            book=''
    if(book==''):
        print("you can return the book with no fine")
    else:
        print("you have to return book",book,"with file equal to number of days",c)
        stu_data[sname][book][1]=tt.cd
        print("your total history is:",stu_data[sname])            
    
def main():
    stu_data={}
    dic={}
    while(True):
        aa=int(input("Enter 1 if you want to continue or 2 if you want to exit:"))
        if(aa==1):
            s={"to kill a mockingbird","the great gatsby","animal farm","the catcher in the rye"
            ,"lord of the flies","the hobbit","rich dad and poor dad","the lord of the rings",
            "the chronicles of narnia","harry potter and the philosopher stone",
            "white fang","the three musketeers","the giver of stars"}
    

            for i in s:
                dic[i]=1
                
            book_type = {"to kill a mockingbird": "text","the great gatsby": "digital",
            "animal farm": "text","the catcher in the rye": "digital","lord of the flies": "text",
            "the hobbit": "digital","rich dad and poor dad": "text","the lord of the rings": "digital",
            "the chronicles of narnia": "text","harry potter and the philosopher stone": "digital",
            "white fang": "text","the three musketeers": "digital","the giver of stars": "text"}   
    
            book_loc= {"to kill a mockingbird": "shelf-12",
            "the great gatsby": "shelf-3","animal farm": "shelf-21",
            "the catcher in the rye": "shelf-9","lord of the flies": "shelf-14",
            "the hobbit": "shelf-30","rich dad and poor dad": "shelf-7",
            "the lord of the rings": "shelf-18","the chronicles of narnia": "shelf-25",
            "harry potter and the philosopher stone": "shelf-11","white fang": "shelf-5",
            "the three musketeers": "shelf-27","the giver of stars": "shelf-16"}
            
            a=int(input("Enter your choice 1-add books,2-search books,3-remove books,4-issue book,5-return book:"))
            if(a==1):
                book_add(s,dic,book_type,book_loc,stu_data)
            elif(a==2):
                book_sea(s,dic,book_type,book_loc,stu_data)
            elif(a==3):
                book_rem(s,dic,book_type,book_loc,stu_data)
            elif(a==4):
                book_iss(s,dic,book_type,book_loc,stu_data)
            elif(a==5):
                book_retu(s,dic,book_type,book_loc,stu_data)
                
                
        elif(aa==2):
            break
main()









