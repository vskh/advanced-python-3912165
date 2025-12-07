# Example file for Advanced Python by Joe Marini
# Demonstrate the use of documentation strings

# PEP 257

def myFunction(arg1, arg2=None):
    """
    Prints the provided arguments.
    
    :param arg1: First argument
    :param arg2: Second argument (optional)
    :return: None
    """
    print(arg1, arg2)


def main():
    print(myFunction.__doc__)


if __name__ == "__main__":
    main()
