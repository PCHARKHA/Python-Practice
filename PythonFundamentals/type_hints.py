# Type Hints

def greet(name: str) -> str:
    return f"Hello {name}"

print(greet("Pranjal"))

# Multiple parameters
def add(a: int, b: int) -> int:
    return a + b

# List
numbers: list[int] = [1, 2, 3]

# Dictionary
student: dict[str, int] = {"Math": 90}