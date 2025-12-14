import re
# \d - matches any single digit (0-9)
# \d\d or \d{2} - matches two consecutive digits

phoneNumRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d')
a = phoneNumRegex.search('my number is 451-333-222')
print('phone number found is'+' '+a.group())

# Adding parentheses will create groups in the regex: (\d\d\d)-(\d\d\d-\d\d\d\d).
# Then you can use the group() match object method to grab the matching
# text from just one group.

phoneNumRegex1 = re.compile(r'(\d\d\d)-(\d\d\d-\d\d\d\d)')
b = phoneNumRegex1.search('My number is 415-555-4242.')
print(b.group(1)) #415
print(b.group(2)) #555-4242
print(b.group(0)) #415-555-4242
print(b.group())  #415-555-4242


# groups() returns a tuple of multiple values
print(b.groups()) #('415', '555-4242')


# to match a parenthesis in a regex we need to use the \ to escape characters
phoneNumRegex2 = re.compile(r'(\(\d\d\d\)) (\d\d\d-\d\d\d\d)')
c = phoneNumRegex2.search('My phone number is (415) 555-4242.')
print(c.groups()) #('(415)', '555-4242')

# The | character is called a pipe. You can use it anywhere you want to match one of many expressions.

heroRegex = re.compile (r'Batman|Tina Fey')
a = heroRegex.search('Batman and Tina Fey.')
print(a.group()) #Batman
b = heroRegex.search('Tina Fey and Batman.')
print(b.group()) #Tina Fey

# The ? character flags the group that precedes it as an optional part of the pattern.
# The regex will match text that has zero instances or one instance.

batRegex2 = re.compile(r'Bat(wo)?man')
a = batRegex2.search('The Adventures of Batman')
print(a.group()) #Batman
b = batRegex2.search('The Adventures of Batwoman')
print(b.group()) #Batwoman

# The * (called the star or asterisk) means “match zero or more”—the group that precedes the star can occur any number of times in the text.
batRegex3 = re.compile(r'Bat(wo)*man')
a = batRegex3.search('The Adventures of Batman')
print(a.group()) #Batman
b = batRegex3.search('The Adventures of Batwoman')
print(b.group()) #Batwoman
c =  batRegex3.search('The Adventures of Batwowowowoman')
print(c.group()) #Batwowowowoman


# The + (or plus) means “match one or more.”
batRegex4 = re.compile(r'Bat(wo)+man')
a = batRegex4.search('The Adventures of Batwoman')
print(a.group()) #Batwoman
b = batRegex4.search('The Adventures of Batwowowowoman')
print(b.group()) #Batwowowowoman
c = batRegex4.search('The Adventures of Batman') #it returns None
if c == None:
    print('it returns None')

# Matching Specific Repetitions with Curly Brackets
haRegex = re.compile(r'(Ha){3}')
a = haRegex.search('HaHaHa')
print(a.group()) #HaHaHa

# Greedy and Nongreedy Matching 
# Python’s regular expressions are greedy by default, which means that in ambiguous situations they will match the longest string possible.
# The non-greedy version of the curly brackets, which matches the shortest string possible, has the closing curly bracket followed by a question mark.

greedyHaRegex = re.compile(r'(Ha){3,5}')
a = greedyHaRegex.search('HaHaHaHaHa')
print(a.group()) #HaHaHaHaHa 

nongreedyHaRegex = re.compile(r'(Ha){3,5}?')
a = nongreedyHaRegex.search('HaHaHaHaHa')
print(a.group()) #HaHaHa


# Regex objects also have a findall() method. While search() will return a Match object of the first matched text
# in the searched string, the findall() method will return the strings of every match in the searched string.

phoneNumRegex3 = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
print(phoneNumRegex3.findall('Cell: 415-555-9999 Work: 212-555-0000')) #['415-555-9999', '212-555-0000']

# If there are groups in the regular expression, then findall() will return a list of tuples.
phoneNumRegex4 = re.compile(r'(\d\d\d)-(\d\d\d)-(\d\d\d\d)')
print(phoneNumRegex4.findall('Cell: 415-555-9999 Work: 212-555-0000')) #[('415', '555', '9999'), ('212', '555', '0000')]


# \d Any numeric digit from 0 to 9.
# \D Any character that is not a numeric digit from 0 to 9.
# \w Any letter, numeric digit, or the underscore character.(Think of this as matching “word” characters.)
# \W Any character that is not a letter, numeric digit, or the underscore character.
# \s Any space, tab, or newline character. (Think of this as matching “space” characters.)
# \S Any character that is not a space, tab, or newline.

# You can define your own character class using square brackets. For example, the character class [aeiouAEIOU] will match any vowel, both lowercase and uppercase.
# You can also include ranges of letters or numbers by using a hyphen.For example, the character class [a-zA-Z0-9] will match all lowercase letters,uppercase letters, and numbers.


# The caret symbol (^) at the start of a regex to indicate that a match must occur at the beginning of the searched text.

beginsWithHello = re.compile(r'^Hello')
a = beginsWithHello.search('Hello world!')
print(a.group()) #Hello

# A dollar sign ($) at the end of the regex to indicate the string must end with this regex pattern.
endsWithNumber = re.compile(r'\d$')
a = endsWithNumber.search('Your number is 42')
print(a.group()) #2

# The . (or dot) character in a regular expression is called a wildcard and will match any character except for a newline.
atRegex = re.compile(r'.at')
a = atRegex.findall('The cat in the hat sat on the flat mat.')
print(a) #['cat', 'hat', 'sat', 'lat', 'mat']

# You can use the dot-star (.*) to stand in for that “anything.”
nameRegex = re.compile(r'First Name: (.*) Last Name: (.*)')
a = nameRegex.search('First Name: Rishi Last Name: Yadav')
print(a.group(1)) #Rishi
print(a.group(2)) #Yadav

# The dot-star uses greedy mode: It will always try to match as much text as possible. 
# To match any and all text in a nongreedy fashion, use the dot, star,and question mark (.*?).

nongreedyRegex = re.compile(r'<.*?>')
a = nongreedyRegex.search('<To serve man> for dinner.>')
print(a.group())  #<To serve man>
greedyRegex = re.compile(r'<.*>')
a = greedyRegex.search('<To serve man> for dinner.>')
print(a.group()) #<To serve man> for dinner.>


# By passing re.DOTALL as the second argument to re.compile(), you can make the dot character match all characters, including the newline character.
newlineRegex = re.compile('.*', re.DOTALL)
a = newlineRegex.search('Serve the public trust.\nProtect the innocent.\nUphold the law.')
print(a.group()) 
# Serve the public trust.
# Protect the innocent.
# Uphold the law. (output)

# Normally, regular expressions match text with the exact casing you specify.
# To make your regex case-insensitive, you can pass re.IGNORECASE or re.I as a second argument to re.compile().

# The sub() method for Regex objects is passed two arguments. 
# The first argument is a string to replace any matches.The second is the string for the regular expression.

namesRegex = re.compile(r'Agent \w+')
a = namesRegex.sub('CENSORED', 'Agent Alice gave the secret documents to Agent Bob.')
print(a) #CENSORED gave the secret documents to CENSORED.


# To ignore whitespace and comments inside the regular expression string.
# This “verbose mode” can be enabled by passing the variable re.VERBOSE as the second argument to re.compile().

phoneRegex = re.compile(r'''(
(\d{3}|\(\d{3}\))? # area code
(\s|-|\.)? # separator
\d{3} # first 3 digits
(\s|-|\.) # separator
\d{4} # last 4 digits
(\s*(ext|x|ext.)\s*\d{2,5})? # extension
)''', re.VERBOSE)