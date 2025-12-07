# Example file for Advanced Python by Joe Marini
# Understanding Python scope


# declare a variable within the global scope
x = 1


# define a local function with a variable "x"
def test():
  global x
  x = 10
  print("x in test() =", x)

# Run the test function and observe the two results
test()
print("x in global scope =", x)

x += 5
test()
print("x after modification in global scope =", x)

# Nested functions create inner scopes. These are called closures:
def multiplier_makes(factor):
  def multiply(number):
    return number * factor
  return multiply

# create a function that multiplies by 3
times3 = multiplier_makes(3)
print("3 times 10 =", times3(10))