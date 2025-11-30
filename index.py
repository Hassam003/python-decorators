from functools import lru_cache
import functools


# Assigning functions to variables
def plus_one(number):
    return number + 1


add_one = plus_one
add_one(5)


# Defining functions inside other functions
def plus_one(number):
    def add_one(number):
        return number + 1

    result = add_one(number)
    return result


plus_one(4)


# Passing functions as arguments to other functions
def plus_one(number):
    return number + 1


def function_call(function):
    number_to_add = 5
    return function(number_to_add)


function_call(plus_one)


# Functions returning other functions
def hello_function():
    def say_hi():
        return "Hi"
    return say_hi


hello = hello_function()
hello()


# Inner Functions and Closures
def outer_function(message):
    def inner_function():
        print(f"Message from closure: {message}")
    return inner_function


closure_function = outer_function("Hello, closures!")
closure_function()


def simple_decorator(func):
    def wrapper():
        print("Before the function call")
        func()
        print("After the function call")
    return wrapper


@simple_decorator
def greet():
    print("Hello!")


greet()


# Creating Your First Decorator
def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase

    return wrapper


def say_hi():
    return 'hello there'


decorate = uppercase_decorator(say_hi)
decorate()


# Using the @ syntax
@uppercase_decorator
def say_hi():
    return 'hello there'


say_hi()


# Stacking Multiple Decorators
def split_string(function):
    @functools.wraps(function)
    def wrapper():
        func = function()
        splitted_string = func.split()
        return splitted_string

    return wrapper


@split_string
@uppercase_decorator
def say_hi():
    return 'hello there'


say_hi()


# Accepting Arguments in Decorators
def decorator_with_arguments(function):
    def wrapper_accepting_arguments(arg1, arg2):
        print("My arguments are: {0}, {1}".format(arg1, arg2))
        function(arg1, arg2)
    return wrapper_accepting_arguments


@decorator_with_arguments
def cities(city_one, city_two):
    print("Cities I love are {0} and {1}".format(city_one, city_two))


cities("Nairobi", "Accra")


# General-Purpose Decorators with *args and **kwargs
def a_decorator_passing_arbitrary_arguments(function_to_decorate):
    def a_wrapper_accepting_arbitrary_arguments(*args, **kwargs):
        print('The positional arguments are', args)
        print('The keyword arguments are', kwargs)
        function_to_decorate(*args)
    return a_wrapper_accepting_arbitrary_arguments


@a_decorator_passing_arbitrary_arguments
def function_with_no_argument():
    print("No arguments here.")


function_with_no_argument()


# Passing Arguments to Decorators
def decorator_maker_with_arguments(decorator_arg1, decorator_arg2, decorator_arg3):
    def decorator(func):
        def wrapper(function_arg1, function_arg2, function_arg3):
            "This is the wrapper function"
            print("The wrapper can access all the variables\n"
                  "\t- from the decorator maker: {0} {1} {2}\n"
                  "\t- from the function call: {3} {4} {5}\n"
                  "and pass them to the decorated function"
                  .format(decorator_arg1, decorator_arg2, decorator_arg3,
                          function_arg1, function_arg2, function_arg3))
            return func(function_arg1, function_arg2, function_arg3)

        return wrapper

    return decorator


pandas = "Pandas"


@decorator_maker_with_arguments(pandas, "Numpy", "Scikit-learn")
def decorated_function_with_arguments(function_arg1, function_arg2, function_arg3):
    print("This is the decorated function and it only knows about its arguments: {0}"
          " {1}" " {2}".format(function_arg1, function_arg2, function_arg3))


decorated_function_with_arguments(pandas, "Science", "Tools")


# Class-Based Decorators
class UppercaseDecorator:
    def __init__(self, function):
        self.function = function

    def __call__(self, *args, **kwargs):
        result = self.function(*args, **kwargs)
        return result.upper()


@UppercaseDecorator
def greet():
    return "hello there"


print(greet())


# Real-World Decorator Use Case: Caching
@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(50))  # Subsequent calls with the same argument are much faster
