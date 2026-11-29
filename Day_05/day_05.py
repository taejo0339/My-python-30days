# empty_list = list() # this is an empty list, no item in the list [ ]   ← 상자는 있는데 안에 아무것도 없는 상태
# print(len(empty_list)) # 0

# # list of fruits
# fruits = ['banana', 'orange', 'mango', 'lemon']
# vegetables = ['Tomato', 'Potato', 'Cabbage',
#               'Onion', 'Carrot']    # list of vegetables
# animal_products = ['milk', 'meat', 'butter',
#                    'yogurt']        # list of animal products
# web_techs = ['HTML', 'CSS', 'JS', 'React', 'Redux',
#              'Node', 'MongDB']      # list of web technologies
# countries = ['Finland', 'Estonia', 'Demark', 'Sweden', 'Norway']

# # print the lists and it length
# print('Fruits:', len(fruits))
# print('Number of fruits:', len(fruits))
# print('Vegetables:', vegetables)
# print('Number of vegetables:', len(vegetables))
# print('Animal products:', animal_products)
# print('Number of animal products:', len(animal_products))
# print('Web technologies:', web_techs)
# print('Number of web technologies:', len(web_techs))
# print('Number of countries:', len(countries))

# # Modifying list

# fruits = ['banana', 'orange', 'mango', 'lemon']
# first_fruit = fruits[0] # we are accessing the first item using its index
# print(first_fruit)      # banana
# second_fruit = fruits[1]
# print(second_fruit)     # orange
# last_fruit = fruits[3]  
# print(last_fruit)
# # Last index
# last_index = len(fruits) - 1
# last_fruit = fruits[last_index]

# # Accessing items
# fruits = ['banana', 'orange', 'mango', 'lemon']
# last_fruit = fruits[-1]
# second_fruit = fruits[-2]
# print(last_fruit)       # lemon
# print(second_fruit)     # mango

# # Slicing items
# fruits = ['banana', 'orange', 'mango', 'lemon']
# all_fruits = fruits[0:4]    # it returns all the fruits 모든 과일을 돌려준다
# # this is also give the same result as the above 이것도 위와 같은 결과를 준다
# all_fruits = fruits[0:] # if we don't set where to stop it takes all the rest 어디서 멈출지 정하지 않으면 나머지를 전부 가져온다
# orange_and_mango = fruits[1:3] # it does not include the end index 끝 인덱스는 포함하지 않는다
# orange_mango_lemon = fruits[-3:]


# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits[0] = 'Avocado'
# print(fruits) # ['avocado', 'orange', 'mango','lemon']
# fruits[1] = 'apple'
# print(fruits) # ['avocado', 'orange', 'mango', 'lemon']
# last_fruit = len(fruits)
# fruits[last_index] = 'lime'
# print(fruits)   # ['avocado', 'orange', 'mango', 'lemon']

# # checking items
# fruits = ['banana', 'orange', 'mango', 'lemon']
# does_exist = 'banana' in fruits
# print(does_exist)   # True
# does_exist = 'lime' in fruits
# print(does_exist)   # False

# # Append 리스트 맨 끝에 항목 추가
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits.append('apple')
# print(fruits)   # ['banana', 'orange', 'mango', 'lemon', 'apple']
# fruits.append('lime') # ['banana', 'orange', 'mango', 'lemon', 'apple', 'lime]
# print(fruits)   

# # insert 원하는 자리에 끼워 넣기
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits.insert(2, 'apple')  # orange와 mango 사이에 apple을 끼워 넣는다
# print(fruits)           # ['banana', 'orange', 'apple', 'mango', 'lemon']
# fruits.insert(3, 'lime')  # apple과 mango 사이에 lime을 끼워 넣는다
# print(fruits) # ['banana', 'orange', 'apple', 'mango', 'lime','lemon',]

# # remove
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits.remove('banana')
# print(fruits) # ['orange', 'mango', 'lemon']
# fruits.remove('lemon')
# print(fruits) # ['orange', 'mango']

# # pop
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits.pop()    # pop() 은 pop(-1)과 같다
# print(fruits)   # ['banana', 'orange', 'mango']

# fruits.pop(0)   # 첫 번째 위치
# print(fruits)   # ['orange', 'mango']

# del
# fruits = ['banana', 'orange', 'mango', 'lemon']
# del fruits[0]
# print(fruits)    # ['orange', 'mango', 'lemon']

# del fruits[1]
# print(fruits)    # ['orange', 'lemon']
# del fruits       # fruits 변수 자체를 통째로 삭제
# print(fruits)    # This should give: NameError: name 'fruits' is not defined

# # clear
# # 리스트는 남기고 안의 항목만 전부 비우고 싶다면 fruits.clear()를 써요.
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits.clear()
# print(fruits)      # [] 결과는 빈 리스트가 된다.

# ==================================================
# 리스트 항목 지우기: remove, pop, del, clear
# ==================================================

# 1. remove(값) : "값"으로 지운다
#    - 지울 값을 꼭 넣어야 한다 → remove() 처럼 비우면 TypeError
#    - 같은 값이 여러 개면 "처음 것 하나만" 지운다
#    - 없는 값을 지우려 하면 ValueError
#    예) fruits.remove('banana')

# 2. pop(인덱스) : "위치"로 지운다 (톡 꺼낸다)
#    - 괄호를 비우면 "맨 마지막" 항목을 지운다 → pop() = pop(-1)
#    - 지운 값을 돌려준다 → 변수에 담아서 다시 쓸 수 있다
#    - 없는 위치면 IndexError
#    예) fruits.pop()      # 마지막 항목
#        fruits.pop(0)     # 0번 항목
#        last = fruits.pop()   # 꺼낸 값을 last에 저장

# 3. del : "위치" 또는 "변수 자체"를 지운다
#    - 메서드가 아니라 키워드라서 점(.)과 괄호 없이 쓴다
#    - del fruits[0]    → 0번 항목 하나 삭제
#    - del fruits[1:3]  → 1~2번 항목 삭제 (슬라이싱, 끝 번호는 포함 안 됨)
#    - del fruits       → 변수 자체가 사라진다! 이후에 쓰면 NameError
#    - 지운 값을 돌려주지 않는다

# 4. clear() : 안의 항목을 "전부" 비운다
#    - 리스트(상자)는 남고 내용물만 사라진다 → 결과는 빈 리스트 []
#    예) fruits.clear()   # []

# ---------- 한눈에 비교 ----------
# 방법            | 기준       | 지운 값 돌려줌 | 결과
# remove('값')    | 값         | X             | 그 값 하나 삭제
# pop()/pop(i)    | 위치       | O             | 마지막 / i번 삭제
# del 리스트[i]   | 위치       | X             | i번 삭제 (슬라이싱 가능)
# del 리스트      | 변수 전체  | X             | 변수가 사라짐 (NameError 주의)
# clear()         | 전부       | X             | 빈 리스트 [] 가 남음

# copying a lists 리스트 복사하기
# copy()는 리스트를 똑같이 하나 더 만든다.
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits_copy = fruits.copy()
# print(fruits_copy)      # ['banana', 'orange', 'mango', 'lemon']

# join 리스트 합치기
# positive_numbers = [1, 2, 3, 4, 5]
# zero = [0]
# negative_numbers = [-5, -4, -3, -2, -1]
# integers = negative_numbers + zero + positive_numbers
# print(integers)
# fruits = ['banana', 'orange', 'mango', 'lemon']
# vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
# fruits_and_vegetables = fruits + vegetables
# print(fruits_and_vegetables)

# join with extend (extend로 리스트 합치기)
# num1 = [0, 1, 2, 3]
# num2 = [4, 5, 6]
# num1.extend(num2)
# print('Numbers:', num1)
# negative_numbers = [-5, -4, -3, -2, -1]
# positive_numbers = [1, 2, 3, 4, 5]
# zero = [0]

# negative_numbers.extend(zero)
# negative_numbers.extend(positive_numbers)
# print('Integers:', negative_numbers)
# fruits = ['banana', 'orange', 'mango', 'lemon']
# vegetables = ['Tomato', 'Potato', 'Cabbage', 'Onion', 'Carrot']
# fruits.extend(vegetables)
# print('Fruits and vegetables:', fruits)

# count
# count()는 리스트 안에 어떤 값이 몇 개 있는지 세어 줘요.
# fruits = ['banana', 'orange', 'mango', 'lemon']
# print(fruits.count('orange'))   # 1
# ages = [22, 19, 24, 25, 26, 24, 25, 24]
# print(ages.count(24))           # 3

# # index
# fruits = ['banana', 'orange', 'mango', 'lemon']
# print(fruits.index('orange'))   # 1
# ages = [22, 19, 24, 25, 26, 24, 25, 24]
# print(ages.index(24))           # 2

# # Reverse
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits.reverse()
# print(fruits.reverse())         # None
# ages = [22, 19, 24, 25, 26, 24, 25, 24]
# ages.reverse()
# print(ages.reverse())           # None
# # reverse()는 뒤집기만 하고 대답(돌려주는 값)이 없어서 print()에 넣으면 None(없음)이 나온다 → 먼저 뒤집고, 다음 줄에서 print(fruits) 하기!

# # sort
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruits.sort()               # 오름차순 (작은 것 → 큰 것)
# print(fruits)
# fruits.sort(reverse=True)   # 내림차순 (큰 것 → 작은 것)
# print(fruits)
# ages = [22, 19, 24, 25, 26, 24, 25, 24]
# ages.sort()                 # 오름차순 (작은 것 → 큰 것)
# print(ages)
# ages.sort(reverse=True)     # 내림차순 (큰 것 → 작은 것)
# print(ages)

# ==================================================
# sort() : 정렬 (가지런히 줄 세우기)
# ==================================================
# - sort()              → 오름차순 (작은 것 → 큰 것, a → z)
# - sort(reverse=True)  → 내림차순 (큰 것 → 작은 것, z → a)
# - 원본 리스트가 직접 바뀐다
# - 대답(돌려주는 값)이 없다 → print(리스트.sort())는 None!
#   → 먼저 sort() 하고, 다음 줄에서 print(리스트)
# - 원본을 지키고 싶으면 sorted(리스트) → 정렬된 "새 리스트"를 돌려준다
# - 대문자가 소문자보다 먼저 온다 ('Apple' < 'banana')
#
# reverse()와 차이
# - reverse()           → 지금 순서를 그냥 거꾸로 (크기 상관없음)
# - sort(reverse=True)  → 큰 것부터 정렬

# Exercises - Day 5

# # Exercises: Level 1
# # 1. 
# empty_list = []
# # 2.
# languages = ['Korean', 'English', 'French', 'Chinese', 'Japanese']
# # 3.
# print(len(languages))
# # 4.
# first_language = languages[0]
# middle_language = languages[2]
# last_language = languages[-1]
# print(first_language)
# print(middle_language)
# print(last_language)
# 5.
# mixed_data_types = ['Josephine', 20, 160, 'single', 'Seocho']
# # 6.
# it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
# # 7.
# print(it_companies)
# # 8.
# print(len(it_companies))
# # 9.
# first_my_company = it_companies[0]
# print(first_my_company)
# middle_my_company = it_companies[3]
# print(middle_my_company)
# last_my_company = it_companies[-1]
# print(last_my_company)
# # 10.
# it_companies[0] = 'NVIDIA'
# print(it_companies)
# # 11.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
# it_companies.append('SpaceX')
# print(it_companies)
# # 12.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
# it_companies.insert(3, 'Meta')
# print(it_companies)
# 13.
# it_companies = ['NVIDIA', 'google', 'microsoft', 'apple', 'IBM', 'oracle', 'amazon']
# it_companies[1] = 'GOOGLE'
# print(it_companies)
# 14.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon']
# company = ['#;&nbsp;']
# it_companies.extend(company)
# print(it_companies)
# 15.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon']
# exist = 'Facebook' in it_companies
# print(exist)
# 16.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon']
# it_companies.sort()
# print(it_companies)
# # 17.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon']
# it_companies.sort()
# it_companies.reverse()
# print(it_companies)
# 18.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# # pop() : 한 번에 하나만 꺼낸다 (괄호 안에 위치 하나만)
# # - 여러 개 지우려면 pop을 여러 번 쓰거나, del 리스트[시작:끝] 사용
# # - 앞에서 꺼내면 뒤에 있던 값들이 한 칸씩 당겨지니 위치 주의!
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# print(it_companies[0:3])
# 19.
# print(it_companies[6:9])
# 20.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# print(it_companies[4:5])
# 21.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# it_companies.remove('NVIDIA')
# print(it_companies)
# 22.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# it_companies.remove('Apple')
# print(it_companies)
# 23.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# it_companies.remove('Open AI')
# print(it_companies)
# 24.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# it_companies.clear()
# print(it_companies)
# 25.
# it_companies = ['NVIDIA', 'Google', 'Microsoft', 'Meta', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Open AI']
# del it_companies
# print(it_companies)
# 26.
# front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
# back_end = ['Node','Express', 'MongoDB']
# front_end.extend(back_end)
# print(front_end)
# 27.
# <copy>
# 왼쪽 = 오른쪽
# "오른쪽의 결과를 왼쪽 이름에 저장해라"
# full_stack = front_end.copy()
# redux_index = full_stack.index('Redux')     # Redux의 위치(4)를 변수에 저장                        # 4
# full_stack.insert(redux_index + 1, 'Python')  # Redux 바로 뒤(5)
# full_stack.insert(redux_index + 2, 'SQL')     # Python 바로 뒤(6)
# print(full_stack)
# insert()는 한 번에 값 하나만 넣을 수 있어요.

# Exercises: Level 2
# 2-1
# ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
# ages.sort()
# minimum_age = ages[0]
# maximum_age = ages[-1]
# print(minimum_age)
# print(maximum_age)

# 2-2
# ages.insert(2, 19)
# print(ages)
# ages.append(26)
# print(ages)

# 2-3
# 변수            → 번호 (그냥 숫자)
# 리스트[변수]     → 그 번호에 있는 값
# middle_ages = len(ages) // 2
# middle_ages_two = middle_ages - 1
# print(middle_ages)
# print((ages[middle_ages] + ages[middle_ages_two]) / 2)
# 괄호는 계산 순서를 바꿀 때만 쓴다 (= 오른쪽 전체는 감쌀 필요 없음)
# (24 + 24) / 2 → 24.0 ✅ 더하기 먼저 / 24 + 24 / 2 → 36.0 ❌ 나누기 먼저

# 2-4
# ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
# total_ages = sum(ages)
# count = len(ages)
# all_ages = total_ages / count # // 몫 , % 나머지 , / 진짜 나누기 (소수점까지 포함)
# print(all_ages)

# 2-5
# minimum_age = min(ages)
# maximum_age = max(ages)
# ages_range = maximum_age - minimum_age
# print(ages_range)

# 2-6
# min_avg = abs(min(ages) - all_ages)  
# max_avg = abs(max(ages) - all_ages) 
# print(min_avg > max_avg)

# 1.
'''
countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];
'''

# 1-1.
# middle_countries = len(countries) // 2
# print(countries[middle_countries])

# 1-2.
# 국가 리스트를 앞 리스트, 뒤 리스트 두 개로 나누기
# - 개수가 짝수 → 두 리스트의 개수가 똑같게
#   예) [1, 2, 3, 4, 5, 6] → 앞: [1, 2, 3]  뒤: [4, 5, 6]
# - 개수가 홀수 → 똑같이 못 나누니까, 남는 1개를 앞 리스트에 준다
#   예) [1, 2, 3, 4, 5]    → 앞: [1, 2, 3]  뒤: [4, 5]
# - countries는 195개(홀수) → 앞 98개, 뒤 97개

# front_countries = countries[0:98]
# back_countries = countries[98:]
# print(len(front_countries))
# print(len(back_countries))

# 문제: "처음 세 나라는 각각 꺼내고, 나머지는 scandic countries(북유럽 나라)로"
# one_country, two_country, three_country, *scandic_countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
# print(one_country)
# print(two_country)
# print(three_country)
# print(scandic_countries)