from caslib import *

thing = "The quick \"brown\" fox jumped over the 3 lazy dogs.  Testing 123, testing 123."
command = "print(words[1] | nums[1])"
print(findNextInt(thing))
print(findAllWords(command))
print(findAllSentences(thing))
print(returnAlphabeticalValue(thing))
print(findNextQuote(thing))
pr = ProgramReader('pycaslibtester.py')
print(pr.getBaseVars())