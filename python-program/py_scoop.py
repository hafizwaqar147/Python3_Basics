"""
LEGB Rule in Python - Beginner's Guide

LEGB stands for:
L - Local scope
E - Enclosing scope (outer function locals)
G - Global scope
B - Built-in scope

This script explains each scope and shows basic examples.
"""

# Built-in scope example
# 'print' is a built-in function in Python
print("This is a built-in function example.")

# Global scope variable
x = "global x"

def outer_function():
    # Enclosing scope variable
    x = "enclosing x"

    def inner_function():
        # Local scope variable
        x = "local x"
        print("Inside inner_function:", x)  # Prints local x

    inner_function()
    print("Inside outer_function:", x)  # Prints enclosing x

print("Global scope before calling outer_function:", x)
outer_function()
print("Global scope after calling outer_function:", x)

print("\n--- Demonstrating 'global' keyword ---")

y = 10  # Global variable

def modify_global():
    global y  # Declare y as global to modify it
    y = 20
    print("Inside modify_global:", y)

print("Global y before modify_global():", y)
modify_global()
print("Global y after modify_global():", y)

print("\n--- Demonstrating 'nonlocal' keyword ---")

def outer():
    count = 0  # Enclosing variable

    def inner():
        nonlocal count  # Refers to enclosing variable 'count'
        count += 1
        print("Inside inner:", count)

    inner()
    inner()
    print("Inside outer:", count)

outer()

print("\n--- Summary ---")
print("LEGB rule helps Python decide which variable to use when there are multiple with the same name.")
print("Local = inside current function")
print("Enclosing = inside any outer functions")
print("Global = at the module level")
print("Built-in = predefined names in Python (like print, len, etc.)")