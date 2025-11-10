# Package, Dependencies and Extensions


Python has a small core of features that we can use for most application but they are low-level and not specific to an application which can be added on to so they are specific to needs of a specific application. 


When we look in the standard library we can see maths, random numbers, web development, networking, encryption etc. They are quite low-level and general.


## PyPi

PyPi lists many packages which are developed by the Python community. They are not part of Python Installation. They tend to be more specialised, sophisticated and aimed at a specific application. Some of them can be looking at part of Python Standard Library and building on top of it. Some of the packages on PyPi include:
    • tabulate- takes a list or dictionary and displays it as a neat table. 
    • requests- the de facto standard for managing HTTP(web) requests. 
    • numpy-  used in data science for numerical analysis.
    • pandas- used in data science.
    • jupyter- jupyter notebooks which we have already used. 

Some packages on PyPi are so widely used that they are standard whilst packages are rarely used.  Most packages claim to do the same thing so you need to look at downloads, comments and (most importantly) last update date.  It's a bit like choosing a used car you check the tyres, brakes, steering etc and go for a test drive in it. 

To understand why packages need to be managed, we need to understand dependencies. Many packages depend on other packages such as pandas requiring numpy. This is all good but numpy used other packages and pandas use other packages so this requires some automation. 

A Python programmer will be working on various projects which will have different dependencies so we don't to have to install the dependencies because we won't remember what a certain package requires.  Therefore, it is better to manage a local environment within a project. This also allows different projects to use different versions of Python.

The Python solution is to manage a Virtual Environment. This copies the Python Install into the project's file space. The Dependencies are then installed here. The Environment contains binary files so we shouldn't go into Git. Instead, a plain text file is used to record the dependencies, and a README can be used if required. 

The standard Python package manager is pip. It can install packages and knows what dependencies are also needed. 

requirements.txt is an example of a convention. Conventions like these are important. 