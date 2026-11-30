# # Creating a Tuple 튜플 만들기
# empty_tuple = ()
# # or using the tuple constructor 또는 튜플 생성자(tuple constructor)를 사용
# empty_tuple = tuple()

# tpl = ('item1', 'item2', 'item3')

# fruits = ('banana', 'orange', 'mango', 'lemon')

# # Tuple length 튜플의 길이
# tpl = ('item1', 'item2', 'item3')
# len(tpl)
# print(tpl)

# # Accessing Tuple Items 튜플의 아이템에 접근하기
# tpl = ('item1', 'item2', 'item3')
# first_item = tpl[0]
# second_item = tpl[1]

# fruits = ('banana', 'orange', 'mango', 'lemon')
# first_fruit = fruits[0]
# second_fruit = fruits[1]
# last_index = len(fruits) - 1
# last_fruit = fruits[last_index]

# # Negative indexing
# tpl = ('item1', 'item2', 'item3', 'item4')
# first_item = tpl[-4]
# second_item = tpl[-3]

# fruits = ('banana', 'orange', 'mango', 'lemon')
# first_fruit = fruits[-4]
# second_fruit = fruits[-3]
# last_fruit = fruits[-1]

# # Slicing tuples 튜플 슬라이싱 
# # Range of Positive Indexes 양수 인덱스 범위
# tpl = ('item1', 'item2', 'item3', 'item4')
# all_items = tpl[0:4]    # all items
# all_items = tpl[0:]     # all items
# middle_two_items = tpl[1:3] # does not include item at index 3 

# fruits = ('banana', 'orange', 'mango', 'lemon')
# all_fruits = fruits[0:4]    # all items
# all_fruits = fruits[0:]     # all items
# orange_mango = fruits[1:3]  # doesn't include item at index 3
# orange_to_the_rest = fruits[1:]


# # Range of Negative Indexes 음수 인덱스 범위
# tpl = ('item1', 'item2', 'item3', 'item4')
# all_items = tpl[-4:]        # all items
# middle_two_items = tpl[-3:-1]   # doesn't include item at index 3 (-1)

# fruits = ('banana', 'orange', 'mango', 'lemon')
# all_fruits = fruits[-4:]    # all items
# orange_mango = fruits[-3:-1]    # doesn't include item at index 3
# orange_to_the_rest = fruits[-3:]

# Changing Tuples to Lists 튜플을 리스트로 바꾸기
'''
# 리스트 → 수정 가능 ✅
fruits_list = ['banana', 'orange', 'mango']
fruits_list[0] = 'apple'
print(fruits_list)    # ['apple', 'orange', 'mango']

# 튜플 → 수정 불가 ❌
fruits_tuple = ('banana', 'orange', 'mango')
fruits_tuple[0] = 'apple'
# TypeError: 'tuple' object does not support item assignment
'''

# tpl = ('item1', 'item2', 'item3','item4')
# lst = list(tpl)

# fruits = ('banana', 'orange', 'mango', 'lemon')
# fruits = list(fruits)
# fruits[0] = 'apple'
# print(fruits)   # ['apple', 'orange', 'mango', 'lemon']
# fruits = tuple(fruits)
# print(fruits)   # ('apple', 'orange', 'mango', 'lemon')

# Checking an Item in a Tuple 튜플에 아이템이 있는지 확인하기
# tpl = ('item1', 'item2', 'item3', 'item4')
# print('item2' in tpl) # True

# fruits = ('banana', 'orange', 'mango', 'lemon')
# print('orange' in fruits) # True
# print('apple' in fruits)  # False
# fruits[0] = 'apple' 
# TypeError: 'tuple' object does not support item assignment
# 튜플은 아이템을 바꿀 수 없다는 에러

# Joining Tuples 튜플 연결하기
# tpl1 = ('item1', 'item2', 'item3')
# tpl2 = ('item4', 'item5', 'item6')
# tpl3 = tpl1 + tpl2
# print(tpl3)

# fruits = ('banana', 'orange', 'mango', 'lemon')
# vegetables = ('Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot')
# fruits_and_vegetables = fruits + vegetables
# print(fruits_and_vegetables)

# Deleting Tuples 튜플 삭제하기
# tpl1 = ('item1', 'item2', 'item3')
# del tpl1
# del은 print를 사용할 수 없다.


# fruits = ('banana', 'orange', 'mango', 'lemon')
# del fruits

# ==================================================
# 함수(function) vs 메서드(method)
# ==================================================
# 함수   : 이름(값)    → 혼자서 쓰는 공용 도구, 여러 자료형에 다 쓸 수 있다
#          예) len(fruits), print(), type(), sum(), list(), tuple()
# 메서드 : 값.이름()   → 그 자료형이 스스로 가진 기능, 점(.) 앞에 "누구의 기능인지" 꼭 쓴다
#          예) fruits.append('kiwi'), word.upper(), tpl.count('a')
#
# - 메서드는 그 자료형에만 있다 → 'hello'.append('!')  ❌ AttributeError
# - 메서드를 점 없이 쓰면 에러   → index('Redux')      ❌ NameError
# - del은 함수도 메서드도 아닌 "키워드" → 괄호 없이 del 변수, print() 안에 못 넣는다
# ==================================================
# 키워드(keyword) = 예약어
# ==================================================
# - 파이썬이 특별한 의미로 미리 찜해 둔 단어 (문법 그 자체)
# - 변수 이름으로 쓸 수 없다 → del = 5  ❌ SyntaxError
# - 괄호 없이 단어 그대로 쓴다 → del fruits, 'a' in fruits
# - VS Code에서 다른 색으로 표시된다
#
# 지금까지 만난 키워드
# - True, False, None
# - and, or, not, is, in
# - del
# - if, else, for (앞으로 배움)
#
# 함수     : 이름(값)     예) len(fruits)
# 메서드   : 값.이름()    예) fruits.count('a')
# 키워드   : 단어 그대로   예) del fruits
#
# 전체 목록 보기 → import keyword / print(keyword.kwlist)

# Exercises: Level 1
# empty_tuple = () 

# my_sister = ('Esther', 'Olivia') # 튜플을 만드는 건 괄호가 아니라 쉼표이다.
# my_brother = ('David', 'Leo')

# siblings = my_sister + my_brother

# print(len(siblings))

# parents = ('Noah', 'Sophia')
# family_members = siblings + parents
# print(family_members)

# Exercises: Level 2
# ==================================================
# 언패킹 * 동작 원리 : 변수 위치
# ==================================================
# 파이썬은 왼쪽부터 채우지 않는다!
# 1. 전체 개수를 센다
# 2. * 가 가져갈 개수 = 전체 개수 - (* 없는 변수 개수)
# 3. 위치대로 나눈다
#
# * 앞의 변수 → 앞에서부터 1개씩
# * 뒤의 변수 → 뒤에서부터 1개씩
# * 변수      → 가운데 남은 것 전부 (리스트)
#
# 예시 1) * 가 맨 앞
# *siblings, father, mother = ('Esther', 'Olivia', 'David', 'Leo', 'Noah', 'Sophia')
# 6 - 2 = 4 → siblings = ['Esther', 'Olivia', 'David', 'Leo']
#             father = 'Noah' (뒤에서 두 번째), mother = 'Sophia' (맨 뒤)
#
# 위 코드는 이것과 똑같다
# father   = family_members[-2]
# mother   = family_members[-1]
# siblings = list(family_members[:-2])
#
# 예시 2) * 가 가운데
# first, *middle, last = (1, 2, 3, 4, 5)
# 5 - 2 = 3 → first = 1 (앞에서), last = 5 (뒤에서), middle = [2, 3, 4]
#
# 예시 3) 개수가 바뀌어도 OK
# *siblings, father, mother = ('E', 'O', 'D', 'L', 'M', 'N', 'S')   # 7개
# 7 - 2 = 5 → siblings = ['E', 'O', 'D', 'L', 'M'], father = 'N', mother = 'S'
#
# * 는 한 번만! 두 개면 누가 몇 개 가져갈지 계산할 수 없다
# - 파이썬은 변수 이름의 뜻을 모른다 → 개수와 위치(순서)만 보고 나눈다
# ----------------------------------------------------------------------------

# family_members = ('Esther', 'Olivia', 'David', 'Leo', 'Noah', 'Sophia')
# *siblings, father, mother = family_members
# print(siblings)
# print(father)
# print(mother)

# fruits = ('apple', 'watermelon', 'strawberry')
# vegetables = ('onion', 'garlic', 'tomato')
# animal_products = ('meat', 'milk', 'yogurt')

# food_stuff_tp = fruits + vegetables + animal_products

# food_stuff_lt = list(food_stuff_tp)

# print(food_stuff_lt[4:5])

# print(food_stuff_lt[0:3])
# print(food_stuff_lt[6:])

# del food_stuff_tp
# print('orange' in food_stuff_tp)

# nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
# print('Estonia' in nordic_countries)
# print('Iceland' in nordic_countries)

# 변수 이름 끝을 보면 자료형이 보인다
# _tp → tuple → ( )  예) food_stuff_tp = ('apple', 'onion')
# _lt → list  → [ ]  예) food_stuff_lt = ['apple', 'onion']
