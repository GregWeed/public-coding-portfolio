class Stack:
    """
        Step-by-step logic

        1. Initialize an empty stack to hold opening brackets as you encounter them.
        2. Create a lookup map pairing each closing bracket to its matching opening bracket (e.g., ')': '(',
        ']': '[', '}': '{').
        3. Iterate through each character in the input string:
            • If it's an opening bracket ((, [, {), push it onto the stack.
            • If it's a closing bracket (), ], }):
                • Check if the stack is empty. If it is, there's no matching opening bracket—return False.
                • Pop the top element from the stack. If it doesn't match the expected opening bracket from your map,
                return False.
            • Ignore any other characters (letters, numbers, spaces, operators) if you're parsing full expressions.
        4. Check the stack at the end: Once the loop finishes, return True only if the stack is completely empty. Any
        leftover items mean an opening bracket was never closed.
    """

    def __init__(self, s):
        self.s = s
        self.stack = []

        self.key = {"(": ")", "[": "]", "{": "}"}

    def push(self, obj):
        self.stack.append(obj)

    def pop(self):
        return self.stack.pop()

    def peek(self, stack):
        return stack[0]

    def is_empty(self):
        if len(self.stack) == 0:
            return True
        else:
            return False

    def size(self):
        return len(self.stack)

    def is_balanced(self):

        even = len(self.s) % 2 == 0
        if even is False:
            return False

        for i in self.s:
            if i in self.key:
                self.push(i)

            elif i in self.key.values():
                if self.is_empty():
                    return False

                if self.key[self.pop(self.stack)] != i:
                    return False

        return self.is_empty()
