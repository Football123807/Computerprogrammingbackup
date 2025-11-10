# Bugs 

Programs have bugs. It is impossible to demonstrate that even the very simplest program doesn't have a bug in it. The best we can do is build up confidence that a program, works most of the time. 

What is a Bug?

A bug is a mistake in a program that causes it to behave unexpectedly or incorrectly. Bugs can arise from a variety of sources, including misunderstandings of the problem domain, incorrect assumptions, and simple human error.  

They can lead to a range of issues, from minor glitches to major system failures. 

There are two types of errors in programming:

•  Syntax errors which is when the program does not follow the rules of the language
• Logic(semantic) errors are when the program runs but does not do what you intended. 

Logic errors neatly break down into two possibilities:

    • The program doesn't do what was intended. This is more problematic than the latter.
    • The program does do what we intend, but this is not what it should be doing. This is not really the programmer's fault. 

There are two ways in which bugs can show itselves:

    • The program appears to run correctly but produces incorrect results in some situations. 
    • The program fails(crashes) in some situations. 


Some error conditions are more likely than others. 
Obvious errors should clearly be handled gracefully. 

But there comes a point where this is not worthwhile considering the effort in programming and the additional size of the program.

Hence the infamous 'Blue Screen of Death' and similar fallbacks. 

## Preventing bugs

    • Code Reviews which is when a code is reviewed by another developer. This is managed in Git, using branches.  This is known as a pull request.
    • Pair Programming. Two devs use one keyboard, mouse etc and program, together. This is sometimes part of "Extreme Programming" or XP. 

## Quick fixes

Sometimes a fix for a bug is obvious. Often there is more than one way to achieve the fix:
    • A properly engineered ,long term fix.
    • A quick and dirty hack that will solve the problem in the short-term.  

How do we find and understand the bugs that are there?

    • Dry Running which means to execute the code by "by hand" and examine results. This assumes that we know in what situation the code fails.
    • Using a debugger which is a tool that will allow us to stop a program at a certain point, and then run it one line at a time to see how it progresses.  
    • Pepper it with print statements to examine data at various points. This can be quick and easy and can be very effective but the downside is that we have to remove the print statements. 
    • Build in Debugging by adding a constant value that can be set as a Boolean. 
    • Logging by coding the program so that it logs what it is doing to some file. 
    • Logging levels by coding the program so that it logs  what it is doing to some file. 
    • Walk away and come back to it later. 
    • Show your code to a friend and ask them to explain the problem. 
    • Explain your code to a rubber duck. 


    
    
    



