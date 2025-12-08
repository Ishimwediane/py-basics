import logging

# -------------------------
# Configure logging ONCE
# -------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(funcName)s | %(message)s",
    filename="app.log",
    filemode="a"
)

logger = logging.getLogger("myapp")

# -------------------------
# Exception-handling functions
# -------------------------
def read_file(filename):
    """Reads a file and logs errors if not found"""
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
            logger.info(f"Successfully read file: {filename}")
            return lines
    except FileNotFoundError:
        logger.error(f"File not found: {filename}")
        return None

def get_age():
    """Prompts user for age with validation"""
    try:
        age = int(input("Enter your age: "))
        if age < 0:
            raise ValueError("Age cannot be negative")
        logger.info(f"User entered age: {age}")
        return age
    except ValueError as e:
        logger.warning(f"Invalid input for age: {e}")
        return None

def write_file(filename, content):
    """Writes content to a file safely"""
    try:
        with open(filename, "w") as f:
            f.write(content)
            logger.info(f"Successfully wrote to file: {filename}")
    except FileNotFoundError:
        logger.error(f"Cannot write to file: {filename}")

def calculate_average(numbers):
    """Calculates average with logging"""
    if not numbers:
        logger.error("Cannot calculate average: list is empty")
        raise ValueError("List is empty")
    total = sum(numbers)
    average = total / len(numbers)
    logger.info(f"Calculated average: {average}")
    return average

def greet(name):
    """Greets user"""
    logger.info(f"greet() called with name={name}")
    return f"Hello, {name}"

def divide(a, b):
    """Divides numbers with multi-level logging"""
    logger.info(f"divide() called with a={a}, b={b}")
    if b == 0:
        logger.warning("Divider is zero! Returning None")
        return None
    result = a / b
    if result > 100:
        logger.critical(f"Result is very high: {result}")
    logger.info(f"divide() returning {result}")
    return result

# -------------------------
# Example usage
# -------------------------
greet("John")
divide(10, 2)
divide(10, 0)
divide(200, 1)
calculate_average([1,2,3,4,5])
read_file("file.tsx")
write_file("output.txt", "Hello world")
get_age()
