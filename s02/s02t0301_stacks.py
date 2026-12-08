# Importar el nodo
from s02t0108_node import Node


# Empezar la definición de la pila
class Stack:
    # Constructor
    def __init__(self):
        self.top = None
        self.size = 0

    # Verifica si está vacía
    def is_empty(self):
        return self.size == 0

    # Método Push (apilar)
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Método Pop (desapilar)
    def pop(self):
        if self.is_empty():
            return None
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # Método Peek (inspeccionar el elemento superior sin retirarlo)
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # Borrado de pila
    def clear(self):
        self.top = None
        self.size = 0

    # Retorna el tamaño de la pila
    def get_size(self):
        return self.size

    # Imprime el stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)


# Función principal
def main():
    # Creo el stack
    book_stack = Stack()

    # Agregar libros
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las fibras")
    book_stack.push("Pequeño cerdo capitalista")
    book_stack.push("Money coach")
    book_stack.push("Padre rico padre pobre")

    # Orden para leer los libros (LIFO: último en entrar, primero en salir)
    print("Para volverte un maestro")
    print("De las finanzas personales")
    print("Debes leer los libros en el siguiente orden:")
    while not book_stack.is_empty():
        print(book_stack.pop())


if __name__ == "__main__":
    main()