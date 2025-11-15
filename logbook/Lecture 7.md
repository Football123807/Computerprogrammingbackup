## The Happy Path
A program specification specifies what is going to happen in a program if everything goes to plan. 

Happy Path can be tempting to code because it is:
    • the most important
    • well-documented
    • likely the most interesting part and provides the most value. 

## Off the Path 
Occasioanlly, we stray off the path and we need to code what should happen next.  Incorrect results are worse than a code crashing as people rely on computers. 

Most of the time a program will follow The Happy Path. Errors can be an exception to the general rule. Therefore, we shouldn't let them dominate our code. 

The two possible outcomes of error cases:
    • The program will crash.
    • It will display invalid results.

Considering the number of students to be organised into groups, we can confidently say that:
    • The lower bound is zero.
    • The value is an integer.

But what can say is the upper bound? There definitely is one. 

Handling Errors: LBYL
One approach is to look before you leap. (LBYL)

• Common in older programming languages, which often had poor error handling mechanisms so programmers had to be careful to avoid errors instead of just dealing with them when they occured. 


Handling Errors: EAFP( Easier to ask forgiveness than permission)

 This often produces neater code than LBYL and if often the preferred option in modern programming languages such as python. 

We can have an else statement without an if statement. 

## Raise 

We can provoke exceptions using the raise statement. This creates our own error conditions and trigger the exception handling process thus making it essential when there is no user there to read the error message. 
 







