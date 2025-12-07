# Example file for Advanced Python by Joe Marini
# Using special module names


# __name__ is the name of the module
print(f"Module name: {__name__}")

# __file__ contains the path to the file from which the module was loaded
print(f"File path: {__file__}")

# __package__ indicates the package that the module belongs to.
print(f"Package name: {__package__}")

if __name__ == "__main__":
    print("This module is being run directly")
else:
    print("This module has been imported")