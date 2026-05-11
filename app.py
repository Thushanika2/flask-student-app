from flask import Flask

app = Flask(__name__)

  
@app.route("/") 
def home(): 
    return "Welcome to Flask Class" 
  
  
@app.route("/about") 
def about(): 
    return "This is About Page"


@app.route("/contact") 
def contact(): 
    return "Contact Us Page" 
  
  
@app.route("/student/<name>") 
def student(name): 
    return f"Hello {name}, Welcome to Flask" 
  
  
@app.route("/square/<int:number>") 
def square(number): 
    result = number * number 
    return f"Square is {result}" 


@app.route("/cube/<int:number>")
def cube(number):
    result = number * 3
    return f"Cube is {result}" 

  
@app.route("/greet/<name>/<age>")
def greet(name,age):
    return f"Hi {name}! You are {age} years old"


@app.route("/answer/<name>/<age>/<place>")
def answer(name,age,place,number):
    return f"Hi {name}! You are {age} years old.I'm from {place}."


@app.route("/sub/<int:number1>/<int:number2>") 
def sub(number1,number2): 
    result = number1 - number2 
    return f"Substraction is {result}" 


if __name__ == "__main__": 
    app.run(debug=True)