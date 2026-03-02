# Week 1 Version two

# One
def batman():
    return print("I am vengeance. I am the night. I am Batman!")
# batman()

# Two
def madlib(verb):
    return print(f"I have one power. I never {verb}")
verb = "sleep"
# madlib(verb)

# Three
def trilogy(year):
    if year == 2005:
        return print("Batman Begins")
    elif year == 2008:
        return print("The Dark Knight")
    elif year == 2012:
        return print("The Dark Knight Rises")
    else:
        return print(f"Christopher Nolan did not release a BAtman movie in {year}")
year = 2012
# trilogy(year)

# Four
def get_last(items_list):
    if len(items_list) == 0:
        return print(None)
    return print(items_list[-1])
    
items_list = []
# get_last(items_list)

# Five
def concatenate(words):
    concatenated_text = ''.join(words)
    return print(concatenated_text)
words = ["I", "am", "Batman"]
# concatenate(words)

# Six
def squared(numbers):
    squared_numbers = []
    for i in range(len(numbers)):
        squared_numbers.append(numbers[i] ** 2) 
    return print(squared_numbers)
numbers = [1, 2, 3, 4, 5]
# squared(numbers)

# Seven
def nanana_batman(x):
    result = ""
    for i in range(x):
        result += "na"
    return print(result + "batman")
# nanana_batman(5)

# Eight
def find_villain(crowd, villain):
    indices = []
    for index, person in enumerate(crowd):
        if person == villain:
            indices.append(index)
    return print(indices)
crowd = ['Batman', 'Robin', 'Joker', 'Penguin', 'Riddler', 'Joker', 'Robin']
villain = 'Joker'
# find_villain(crowd, villain)

# Nine
def get_odds(nums):
    onlyOdds = []
    for num in nums:
        if num % 2 != 0:
            onlyOdds.append(num)
    return onlyOdds
nums = [1, 2, 3, 4, 5]
# print(get_odds(nums))

# Ten
def up_and_down(lst):
    odd_count = 0
    even_count = 0

    for char in lst:
        if char % 2 != 0:
            odd_count += 1
        if char % 2 == 0:
            even_count += 1
    return odd_count - even_count
lst = [1, 2, 3, 7, 4, 15, 17]
# print(up_and_down(lst))

# Eleven
def running_sum(superhero_stats):
    for i in range(1,len(superhero_stats)):
        superhero_stats[i] = superhero_stats[i-1] + superhero_stats[i]
    return superhero_stats
superhero_stats = [1, 2, 3, 4]
# print(running_sum(superhero_stats))

# Twelve
def shuffle(cards):
    result = []
    n = len(cards) // 2
    for i in range(n):
        result.append(cards[i])
        result.append(cards[n + i])
    return result
cards = ['Joker', 'Queen', 2, 3, 'Ace', 7]
print(shuffle(cards))


    
