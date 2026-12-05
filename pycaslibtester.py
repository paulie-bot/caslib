from caslib import *

thing = "The quick \"brown\" fox jumped over the 3 lazy dogs.  Testing 123, testing 123."
command = "print(words[1] | nums[1])"
print(findNextInt(thing))
print(findAllWords(command))
print(findAllSentences(thing))
print(returnAlphabeticalValue(thing))
print(findNextQuote(thing))
pr = ProgramReader('caslib.py')
print(pr.getBaseVars())
print(pr.getLevelVars(1))
print(pr.getLevelVars(2))
print(pr.getAllVars())
print(pr.debug())

for i in range(10):
	i += 1