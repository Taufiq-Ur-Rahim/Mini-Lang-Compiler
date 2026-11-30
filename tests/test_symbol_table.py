
from compiler.symbol_table import SymbolTable


# Create symbol table
table = SymbolTable()

print("TEST 1: Declaring variables")

table.declare("x", 10)
table.declare("y", 20)
table.declare("result", 30)

print("Variables declared successfully!")

# Test variable lookup
print("\nTEST 2: Looking up variables")

print("x =", table.lookup("x"))
print("y =", table.lookup("y"))
print("result =", table.lookup("result"))

# Test variable update
print("\nTEST 3: Updating variable")

table.update("x", 50)

print("Updated x =", table.lookup("x"))

# Test variable existence
print("\nTEST 4: Checking variable existence")

print("x exists:", table.exists("x"))
print("z exists:", table.exists("z"))

# Display symbol table
table.display()

# Test duplicate declaration
print("\nTEST 5: Duplicate declaration")

try:
    table.declare("x", 100)

except Exception as error:
    print(error)

# Test undeclared variable
print("\nTEST 6: Undeclared variable")

try:
    table.lookup("z")

except Exception as error:
    print(error)
