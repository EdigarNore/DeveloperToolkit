import gc


# Check whether automatic garbage collection is enabled
print("Garbage collection enabled:", gc.isenabled())


# Create two objects that reference each other
class Node:
    def __init__(self, name):
        self.name = name
        self.reference = None


node1 = Node("Node 1")
node2 = Node("Node 2")

# Create a circular reference
node1.reference = node2
node2.reference = node1

print("Circular references created.")


# Remove the external references
del node1
del node2

print("External references removed.")


# Request garbage collection
collected = gc.collect()

print("Garbage collection completed.")
print("Objects collected:", collected)
