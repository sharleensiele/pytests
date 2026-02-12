def calculate_operations(a, b, operations=None):
    """Performs addition, subtraction, and multiplication on two numbers.
    Args:        a (int): The first number.
                 b (int): The second number.
                 operations (list, optional): A list of operation names to perform. If None, all operations are performed.
    Returns:        dict: A dictionary containing the results of the operations.
    """
    if operations is None:
        operations = ["addition", "difference", "product"] 
    result= {}
    if "addition" in operations:
        result["addition"] = a + b
    if "difference" in operations:
        result["difference"] = a - b
    if "product" in operations:
        result["product"] = a * b

    if "division" in operations:
        result["division"] = a / b if b != 0 else "Undefined"

    if "modulus" in operations:
        result["modulus"] = a % b if b != 0 else "Undefined"

    if "exponentiation" in operations:
        result["exponentiation"] = a ** b    
    return result 



