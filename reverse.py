class StringReverser:
    def __init__(self, input_string):
        self.input_string = input_string

    def reverse_words(self):
      
        reversed_string = ' '.join(self.input_string.split()[::-1])
        return reversed_string

if __name__ == "__main__":
    input_string = "Hello world this is Python"
    reverser = StringReverser(input_string)
    print("Original String:", input_string)
    print("Reversed String:", reverser.reverse_words())

