#isNumber - Checks if a character is a number,  returns True if yes,  False if no
#isLetter - Checks if a character is a letter,  returns True if yes,  False if no
#isSymbol - Checks if a character is a symbol,  returns True if yes,  False if no
#isPuncuation - Checks if the character is a punctuation mark,  Return True if yes,  False if no
#isTerminalPunctuation - Checks if a charater is a terminal punctuation mark,  returns True if yes,  False if no
#findNextLetter - Finds the next letter in a string and returns it,  returns "" if nothing is found
#findNextInt - Finds the next integer in a string and returns it,  returns "" if nothing is found
#findNextWord - Finds the next word in a string and returns it,  returns "" if nothing is found
#findNextSentence - Finds the next sentance in a string and returns it,  returns "" if no terminal punctuation is found
#findAllWords - Finds all the words in a string and returns it,  returns [] if nothing is found
#findAllSentances - Finds all the sentances in a string and returns it.  returns [] if none are found
#findNextQuote - Looks for the next quote in a string and returns it.  returns "" if none are found.
#findAllQuotes - Looks for all quotes in a string and returns them.  returns [] if none are found.
#removeListWhitespace - Removes all whitespace elements from a list (i.e '', ' ').  returns the list inputted if none are found
#removeListOccurances - Removes all occurances of an element in a list.  returns the list if none are found
#returnAlphabeticalValue - Returns a list of all letter indexes in the alphabet in a string.  returns [] if no letters are found
#ProgramReader - Class that handles the reading of python programs and returns certain aspects of them
def isNumber(s):
	if s == "1" or s == "2" or s == "3" or s == "4" or s == "5" or s == "6" or s == "7" or s == "8" or s == "9" or s == "0":
		return True
	else:
		return False

def isLetter(s):
	s = s.lower()
	letters = "abcdefghijklmnopqrstuvwxyz"
	if s in letters:
		return True
	else:
		return False

def isSymbol(s):
	if isNumber(s) == False:
		if isLetter(s) == False:
			if s != " ":
				return True
			else:
				return False
		else:
			return False
	else:
		return False

def isPunctuation(s):
	if s == "!" or s == "." or s == "?" or s == "," or s == ";" or s == ":" or s == "-" or s == "—" or s == "\'" or s == "\"" or s == "(" or s == ")" or s == "[" or s == "]" or s == "{" or s == "}":
		return True
	else:
		return False

def isTerminalPunctuation(s):
	if s == "!" or s == "." or s == "?":
		return True
	else:
		return False

def isInQuote(index, s):
	inQuote = False

	for i in range(len(s)):
		if s[i] == "\"" and inQuote == False:
			inQuote = True
		elif s[i] == "\"" and inQuote == True:
			inQuote = False
		elif inQuote == True and i == index:
			return True
		elif inQuote == False and i == index:
			return False


def findNextLetter(s):
	for i in range(len(s)):
		if isLetter(s[i]):
			return s[i]
		else:
			pass

	return ""

def returnAlphabeticalValue(s, caps=False):
	l = []
	if caps == False:
		s = s.lower()

	letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

	for item in s:
		for i in range(len(letters)):
			if letters[i] == item:
				l.append(i+1)

	return l
def findNextInt(s):
	s2 = ""
	numberFound = False

	for i in range(len(s)):
		if isNumber(s[i]) and numberFound == False:
			s2 = s2 + s[i]
			numberFound = True
		elif isNumber(s[i]) and numberFound == True:
			s2 = s2 + s[i]

		elif isNumber(s[i]) == False and numberFound == False:
			pass
		elif isNumber(s[i]) == False and numberFound == True:
			return s2

	if numberFound == True:
		return s2
	else:
		return ""

def findNextWord(s):
	s2 = ""
	letterFound = False

	for i in range(len(s)):
		if isLetter(s[i]) and letterFound == False:
			s2 = s2 + s[i]
			letterFound = True
		elif isLetter(s[i]) and letterFound == True:
			s2 = s2 + s[i]
		elif isLetter(s[i]) == False and letterFound == False:
			pass
		elif isLetter(s[i]) == False and letterFound == True:
			return s2

	return s2

def findAllWords(s):
	s2 = ""
	letterFound = False
	words = []

	for i in range(len(s)):
		if isLetter(s[i]) and letterFound == False:
			s2 = s2 + s[i]
			letterFound = True
		elif isLetter(s[i]) and letterFound == True:
			s2 = s2 + s[i]
		elif isLetter(s[i]) == False and letterFound == False:
			pass
		elif isLetter(s[i]) == False and letterFound == True:
			words.append(s2)
			s2 = ""

	return removeListWhitespace(words)

def findNextQuote(s):
	s2 = ""
	quoteFound = False

	for i in range(len(s)):
		if s[i] == "\"" and quoteFound == False:
			quoteFound = True
		elif s[i] != "\"" and quoteFound == True:
			s2 = s2 + s[i]
		elif s[i] == False and quoteFound == False:
			pass
		elif s[i] == "\"" and quoteFound == True:
			return s2

	return s2

def findAllQuotes(s):
	s2 = ""
	quotes = []
	quoteFound = False

	for i in range(len(s)):
		if s[i] == "\"" and quoteFound == False:
			quoteFound = True
		elif s[i] != "\"" and quoteFound == True:
			s2 = s2 + s[i]
		elif s[i] == False and quoteFound == False:
			pass
		elif s[i] == "\"" and quoteFound == True:
			quotes.append(s2)
			s2 = ""

	return quotes

def removeListOccurances(l, s):
	while s in l:
		l.remove(s)

	return l

def removeListWhitespace(l):
	while '' in l:
		l.remove('')
	return l

def findNextSentence(s, terminalPunctuation=False):
	s2 = ""

	for i in range(len(s)):
		if isTerminalPunctuation(s[i]) == False:
			s2 = s2 + s[i]
		else:
			return s2 + s[i] if terminalPunctuation == True else s2

	return ""

def findAllSentences(s, terminalPunctuation=False):
	s2 = ""
	sentances = []
	for i in range(len(s)):
		if isTerminalPunctuation(s[i]) == False:
			s2 = s2 + s[i]
		else:
			if terminalPunctuation == True:
				sentances.append(s2.strip(" ") + s[i])
			else:
				sentances.append(s2.strip(" "))
			s2 = ""

	return sentances

def countLetters(s):
	count = 0
	for i in range(len(s)):
		if isLetter(s[i]):
			count += 1
		else:
			pass

	return count

def countNumbers(s):
	count = 0
	for i in range(len(s)):
		if isNumber(s[i]):
			count += 1
		else:
			pass
	return count

class ProgramReader:
	def __init__(self, name):
		try:
			with open(name, 'r', encoding='utf-8') as file:
				self.fname = name
				self.lines = file.readlines()
		except:
			print(f"File not found: {name}")

	def getBaseVars(self):
		variables = []
		for i in range(len(self.lines)):
			if "=" in self.lines[i] and "\t" not in self.lines[i]:
				variables.append([self.lines[i].split("=")[0].strip(" "), i+1])

		return variables