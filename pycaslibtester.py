from caslib import *

thing = "The quick brown fox jumped over the 3 \"lazy dogs\".  Testing 123, testing 123."
print(findNextInt(thing))
print(findAllWords(thing))
print(findAllSentences(thing))
print(returnAlphabeticalValue(thing))
print(findNextQuote(thing))
pr = ProgramReader("caslib.py")
print(pr.getAllFuncs())