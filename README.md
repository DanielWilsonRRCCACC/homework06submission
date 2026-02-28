[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/q2vHPT3o)
# Overview 

The goal of this assignment is to have you further practice writing black-box tests using [Selenium](https://www.selenium.dev/). 

# Instructions

Begin by creating (and activating) a virtual environment. Next, install the packages described below. 

```
pip3 install flask flask-login flask-wtf flask-sqlalchemy bcrypt selenium 
```

Next, make sure you are able to run the web app in **src/app**. There are three test cases in [tests/test_signup.py](tests/test_signup.py): 

* testSucessfulSignup
* testUnsucessfulSignupIdExists
* testUnsucessfulSignupPasswordsDontMach

Finish implementing all test cases and submit your code after clearing all of them. Make sure that the pre-condition is properly met and that the pos-condition is properly assessed.Feel free to write your tests using pytest if you prefer it.