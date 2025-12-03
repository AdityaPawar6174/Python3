
# Tuple --> Immutable ordered collection of items
# ()

mytuple = tuple(('hello', 42, 3.14, True))
print(type(mytuple))
print(mytuple)

another_tuple = ('apple', 'banana', 'cherry')
print(another_tuple)


'''
(function) def print(
    *values: object, 
    sep: str | None = ' ', 
    end: str | None = '\n', 
    file: SupportWriter[str] | None = None, 
    flush: Literal[False] = False
) -> None:   
    """Prints the values to a stream, or to sys.stdout by default.
    The values are converted to strings before being printed.
    sep:  str
        :  string inserted between values, default a space.
    end:  str
        :  string appended after the last value, default a newline.
    file:  TextIO or None
        :  a file-like object (stream); defaults to the current sys.stdout.
    flush:  bool
        :  whether to forcibly flush the stream.
    """

help(print)
'''

newlist = list(another_tuple)
newlist.append(78)
print(newlist)

newtuple = tuple(newlist)
print(newtuple)
print(type(newtuple))

# Unpacking tuples
(one, *two, three) = another_tuple
print(one)
print(two)
print(three)