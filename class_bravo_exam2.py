#2a
def is_palindrome(word):
    word = (input("Enter a word"))
    word = word.lower()  
    return word == word[::-1]  

#2b
def fibonacci(n):
    a,b = 0,1
    list = []
    for k in range(10):
        list.append(a)
        a=b
        b=a+b 
    return list