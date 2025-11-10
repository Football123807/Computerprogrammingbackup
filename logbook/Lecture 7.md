## The Happy Path
A program specification specifies what is going to happen in a program. 

Happy Path can be tempting to code because:
    • It is well-documented.
    • It is the most important part. 

## Off the Path 
Sometimes we stray off the path and we need to code what should happen next.  Incorrect results are worse than a code crashing as people rely on computers. 

Most of the time a program will follow The Happy Path. Errors can be an exception to the general rule. Therefore, we shouldn't let them dominate our code. 

The two possible outcomes of error cases:
    • The program will crash.
    • The program will display invalid results. 

Considering the number of students to be organised into groups, we can confidently say that:
    • The lower bound is zero.
    • The value is an integer.

But what can say is the upper bound? There definitely is one. 

Handling Errors: LBYL
One approach is to look before you leap. (LBYL)

The LBYL is common in older programming languages, which often had poor error handling mechanisms. 


Handling Errors: EAFP( Easier to ask forgiveness than permission)

Here, we just do what we want to do which is The Happy Path and handle any errors that may arise. This often produces neater code than LBYL.

We can have an else without an if. 

## Raise 

We can provoke exceptions using the raise statement. This allows us to create our own error conditions and trigger the exception handling process. 

 







