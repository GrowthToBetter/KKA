print("===== 1 ====") 
check = lambda x : "even" if x % 2 == 0 else "odd" #return even if the x % 2 is 0, else return odd
print(check(3))
print(check(4))
print("===== 2 ====")
check = lambda x : "positive" if x > 0 and not 0 else "negative" if x != 0 else "zero"  # return positive if the x isnt 0 and up to 0 , else return negative if  x below to 0
print(check(3))
print(check(-4))
print(check(0))
print("===== 3 ====")
check = lambda x, y : sorted(list(x)) == sorted(list(y)) #return True or False Depend on x which already decompile into list the sort it, for example "listen" -> ["l", "i", "s", "e", "n"] -> ["e", "i", "l", "n", "s"] then compare it to second word
print(check("listen", "silent"))
print(check("hello", "world"))
print("===== 4 ====")
check = lambda x : 1 if x == 0 else x * check(x-1) # using a recursive method to determine factorial, as long the number isnt 0 it will recall itself and multiple it
print(check(5))

print("===== 5 ====")
check = lambda x : list(reversed(x)) == list(x) # return True or False Depend on x which already decompile into list and compare to reverse version of x
print(check("listen"))
print(check("racecar"))
print(check("habibah"))
print("===== 6 ====")
check = lambda x : x== sum(int(d) ** len(str(x)) for d in str(x)) # return True or False Depend on x which compare to the sum of each number x power by its length
print (check(153))
print (check(123))

print("===== 7 ====")

class Bank : # determine of class
    def __init__(self, name, balance): #constructor and parameter for initialization
        self.name = name # determine general name
        self.balance = balance # determine general balance
    def deposit (self, amount): # determine deposit function to add balance
        self.balance += int(amount) # add balance
        return f"Saldo anda sekarang adalah {self.balance}" # return balance
    def withdraw (self, amount): # determine withdraw function to subtract balance
        self.balance -= int(amount) # subtract balance
        return f"Saldo anda sekarang adalah {self.balance}" # return balance
    
account = Bank("Muhammad", 1000000)
print(account.deposit(2000))
print(account.withdraw(500000))

print("===== 8 ====")   

class Student : # determine of class
    def __init__ (self, name): #constructor and parameter for initialization
        self.name = name  # determine general name
        self.grade=[] # determine general grade for each student in list so it can contain multiple grade
    def add_grade (self, grade): # determine add grade
        return f"Grade : {self.grade.append(grade)}" # add grade to emty list
    def average_grade (self): # determine average
        return f"Average : {sum(self.grade)/len(self.grade)}" # return average of grade list

student = Student("Muhammad")
student.add_grade(80)
student.add_grade(90)
print(student.average_grade())