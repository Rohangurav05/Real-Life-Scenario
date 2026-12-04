class Node:
s    def __init__(self,pid,pname,quantity,price):
        self.pid = pid
        self.pname = pname
        self.quantity = quantity
        self.price = price
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # def add_product(self,newNode):
    def add_product(self,pid,pname,quantity,price):
        newNode = Node(pid,pname,quantity,price)
        if self.head == None:
            self.head = newNode
        else:
            temp = self.head
            while temp.next!=None:
                temp = temp.next
            temp.next = newNode

    def search(self,pid):
        temp = self.head
        while temp is not None:
            if pid == temp.pid:
                print("Product id:",temp.pid)
                print("Product name:",temp.pname)
                print("Price:",temp.price)
                return temp
            temp = temp.next
        print("Product not found")

    def update(self,pid,quantity):
        temp = self.head
        while temp is not None:
            if pid == temp.pid:
                temp.quantity = quantity
                print("Updated-->")
            temp = temp.next
        

    def delete(self,pid):
        temp = self.head
        prev = None
        while temp is not None and temp.pid!=pid:
            prev=temp
            temp=temp.next
        if temp is None:
            print("Not found")
            return
        if prev is None:
            self.head = temp.next
        else:
            prev.next = temp.next
        # prev.next = temp.next
        temp = None
        
    def display(self):
        temp = self.head
        while temp!=None:
            print("Product Id:",temp.pid)
            print("Product name:",temp.pname)
            print("Quantity:",temp.quantity)
            print("Price:",temp.price)
            print()

            temp = temp.next

    def highest_price(self):
        if self.head is None:
            print("Empty")
            return
        temp = self.head
        high = temp
        while temp is not None:
            if high.price<temp.price:
                high = temp
            temp = temp.next
        print("highest price",high.price)

    def quan_limit(self,limit):
        temp = self.head
        found= False
        while temp is not None:
            if temp.quantity< limit:
                print(temp.pid)
            found = True
            temp = temp.next
        if not found:
            print("no quantity below limit")


# ll = LinkedList()
# ll.add_product(Node(101,'Rice',5,300))
# ll.add_product(Node(102,'Wheat',33,250))
# ll.display()
# # ll.update(101,40)
# print("-->")
# # ll.delete(104)
# # ll.display()
# # print("search")
# # ll.search(102)
# ll.highest_price()
# ll.quan_limit(15)
ll = LinkedList()
print("---------------")
while True:
    # print("---------------")
    print("1.Add")
    print("2.Search")
    print("3.Update")
    print("4.Delete")
    print("5.Display")
    print("6.High price")
    print("7.Limit")
    print("8.Exit")
    choice = int(input("Enter choice:"))
    if choice==1:
        pid = int(input("Enter number:"))
        pname = input("ENter product name:")
        quantity = int(input("Enter quantity:"))
        price = int(input("Enter price:"))
        ll.add_product(pid,pname,quantity,price)
    elif choice==2:
        pid = int(input("Enter pid to search"))
        ll.search(pid)
    elif choice == 3:
        pid = int(input("Enter pid to update"))
        quantity = int(input("Enter quantity to update"))
        ll.update(pid,quantity)
    elif choice==4:
        pid = int(input("Enter pid to delete"))
        ll.delete(pid)
    elif choice==5:
        ll.display()
    elif choice==6:
        ll.highest_price()
    elif choice==7:
        limit = int(input("Enter limit"))
        ll.quan_limit(limit)
    elif choice==8:
        break
    else:
        print("Invalid")