"""
An iterator in Python is any object that can be iterated (looped) over using a for loop or with the next() function. 
    Iterators are objects that implement two key methods:

__iter__(): This method returns the iterator object itself. It is called when the object is used in a for loop or
     when iter() is called on it.

__next__(): This method returns the next value in the sequence. If there are no more items to return,
     it raises a StopIteration exception.
"""

