# Exception Handling - NCERT

## Exercise

### Q1. “Every syntax error is an exception but every exception cannot be a syntax error.” Justify the statement.

Answer - Every syntax error is an exception but every exception cannot be a syntax error. This statement is absolutly correct because syntax errors are specific type of exception, while exceptions include many other kinds of errors that occur during program execution.

### Q2. When are the following built-in exceptions raised? Give examples to support your answers.

### a) ImportError

### b) IOError

### c) NameError

### d) ZeroDivisionError

Answer :-

<b>(a) ImportError</b> - It is raised when the important module or function is not known to python interpreter.<br/>
<b>(b) IOError -</b> It is raised when the file specified in a program statement cannot be
opened.<br>
<b>(c) NameError -</b> It is raised when a variable name ( local/global) is not defined.<br/>
<b>(d) ZeroDivisionError -</b> It is raised when the denominator in a division operation is zero

### Q3. What is the use of a raise statement? Write a code to accept two numbers and display the quotient. Appropriate exception should be raised if the user enters the second number (denominator) as zero (0).

Answer - The raise statement is used to raise an exception.The Program is at [P01_Quotient.py](../Programs/P01_Quotient.py)

### Q4. Use assert statement in Question No. 3 to test the division expression in the program.
Answer - [P02_Quotient_With_Assert.py](../Programs/P02_Quotient_With_Assert.py)

### Q5. Define the following: a)  Exception Handling  b) Throwing an exception c) Catching an exception
Answer :-
(a) Exception Handling
Exception Handling is the process of handling runtime errors (exceptions) in a program so that the program does not terminate abnormally and can continue its execution.

(b) Throwing an Exception
Throwing an exception means explicitly raising an exception using the raise statement when an error condition occurs.

(c) Catching an Exception
Catching an exception means handling an exception using the try and except blocks so that the program can recover from the error.

### Q6. Explain catching exceptions using try and except block
Exceptions can be caught and handled using the try and except blocks. The code that may generate an exception is written inside the try block. If an exception occurs, the control is transferred to the matching except block, where the exception is handled. This prevents the program from terminating abruptly.
```py
try:
    # code that may raise an exception
except ExceptionType:
    # code to handle the exception
```

### Q7. Consider the code given below and fill in the blanks.
```py
print(" Learning Exceptions...")
try:
    num1= int(input ("Enter the first number"))
    num2=int(input("Enter the second number"))
    quotient=(num1/num2)
    print ("Both the numbers entered were correct")

except _____________:# to enter only integers
    print (" Please enter only numbers")

except ____________:  # Denominator should not be zero 
    print(" Number 2 should not be zero")
else:   
    print(" Great .. you are a good programmer")
___________:  # to be executed at the end
    print(" JOB OVER... GO GET SOME REST")
```
Answer - [P03_Exception_Handling.py](../Programs/P03_Exception_Hadling.py)

### Q8. You  have  learnt  how  to  use  math  module  in  Class  XI.  Write  a  code  where  you  use  the  wrong  number  of  arguments  for  a  method  (say  sqrt()  or  pow()).  Use  the  exception  handling  process  to  catch  the  ValueError  exception
Answer - [P04_Math_Exception_Handling](../Programs/P04_Math_Exception_Handling.py)

### Q9. What is the use of finally clause? Use finally clause in the problem given in Question No. 7.
Answer - The finally clause contains code that is always executed, whether an exception occurs or not. It is generally used for cleanup tasks such as closing files, releasing resources, etc.<br/>
Program :- [P03_Exception_Handling.py](../Programs/P03_Exception_Hadling.py)