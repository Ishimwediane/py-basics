def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.

    Args:
        numbers (list): A list of numeric values

    Returns:
        float: The average of the numbers

    Raises:
        ValueError: If the list is empty

    Example:
        >>> calculate_average([1, 2, 3, 4, 5])
        3.0
    """
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)


# Access docstring
print(calculate_average.__doc__)


def create_user(username, email, age=None):
    """
    Create a new user account.

    Args:
        username (str): The username for the account
        email (str): The user's email address
        age (int, optional): The user's age. Defaults to None.

    Returns:
        dict: A dictionary containing user information

    Examples:
        >>> create_user("alice", "alice@example.com")
        {'username': 'alice', 'email': 'alice@example.com', 'age': None}
    """
    return {
        "username": username,
        "email": email,
        "age": age
    }

def SumAll(*args):
    total =0
    for num in args:
        total+=num
    return total
print(SumAll(1,2,3))
print(SumAll(2,3,4,5,6))

def print_user_info(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
print_user_info(name="alice",age=30)

add=lambda a,b:a+b
print(add(2,3))

square =lambda x:x**2
print(square(2))

student=[
    {"name":"Alice","grade":85},
    {"name":"muhire","grade":70}
    ]
sort_student=sorted(student,key=lambda s:s["name"],reverse=True)
print(sort_student)

numbers=[1,2,3,4]
sqare=list(map(lambda x:x**2,numbers))
print(sqare)

filter_number=list(filter(lambda x:x%2==0,numbers))
print(filter_number)