# # syntax 문법
# st = {}
# # or
# st = set()

# st = {'item1', 'item2', 'item3', 'item4'}
# fruits = {'banana', 'orange', 'mango', 'lemon'}

# # Getting Set's Length 세트의 길이 구하기
# st = {'item1', 'item2', 'item3', 'item4'}
# len(st)

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# len(fruits)

# # Checking an Item 항목 확인
# st = {'item1', 'item2', 'item3', 'item4'}
# print("Does set st contain item3? ", 'item3' in st)
# # Does set st contain item3? True (세트 st에 item3이 들어 있나요? True)

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# print('mango' in fruits)  # True

# Adding Items to a Set 세트에 항목 추가
# add() 는 하나의 항목 추가
# ==================================================
# add() vs update()
# ==================================================
# add(값)      → 값 1개 추가                    예) st.add('item5')
# update(묶음) → 묶음 안의 값을 하나씩 풀어서 여러 개 추가
#                예) st.update(['item5', 'item6'])

# update()에 리스트 [ ], 튜플 ( ), 세트 { } 중 뭘 넣어도 결과는 같다
# - 묶음은 포장지일 뿐 → 풀고 나면 값만 세트에 들어간다
# - 세트 규칙 적용 → 순서 없음 + 중복 자동 제거
#   예) st.update(['b', 'b', 'a']) → {'a', 'b'}
# - 보통은 리스트 [ ] 사용, 이미 튜플/세트 변수가 있으면 그대로 넣으면 된다
# - 리스트의 append() / extend() 관계와 같다

# - 주의! update('item5') → 문자열을 한 글자씩 풀어서 {'i', 't', 'e', 'm', '5'} 추가 😱
#   → 1개만 넣을 땐 add('item5') 또는 update(['item5'])
# st = {'item1', 'item2', 'item3', 'item4'}
# st.add('item5')

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# fruits.add('lime')

# # update() 는 여러 항목 추가
# st = {'item1', 'item2', 'item3', 'item4'}
# st.update(['item5', 'item6', 'item7'])

# fruits는 세트, vegetables는 튜플이라 종류는 다르지만
# update()는 묶음 안의 값을 하나씩 풀어서 넣기 때문에 결합할 수 있어요✅ 
# fruits = {'banana', 'orange', 'mango', 'lemon'}
# vegetables = ('tomato', 'potato', 'cabbage','onion', 'carrot')
# fruits.update(vegetables)

# # Removing Items from a Set 세트에서 항목 제거
# st = {'item1', 'item2', 'item3', 'item4'}
# # remove() 는 없는 항목 제거 시 에러 발생
# st.remove('item2')

# # pop 항목 제거 시 랜덤으로 제거, 제거된 항목 반환
# fruits = {'banana', 'orange', 'mango', 'lemon'}
# fruits.pop()  # 랜덤으로 제거, 제거된 항목 반환
# print(fruits)  # {'banana', 'mango', 'lemon'} 

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# removed_item = fruits.pop()
# print('Removed Item:', removed_item)  # 제거된 항목 출력
# 세트 pop() : 아무거나 하나 꺼내고, 꺼낸 값을 돌려준다
# - fruits.pop()                → 꺼낸 값을 안 받음 → 사라짐
# - removed_item = fruits.pop() → 꺼낸 값을 변수에 저장 → 나중에 쓸 수 있음
# - pop()만 쓰면 ❌ NameError → 메서드라서 세트.pop() 으로 써야 한다
# - 리스트 pop() : 마지막 값 (위치 지정 가능)
#   세트 pop()   : 아무거나 하나 (순서가 없어서 위치 지정 불가)

# # Clearing Items in a Set 세트의 항목 지우기
# st = {'item1', 'item2', 'item3', 'item4'}
# st.clear()

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# fruits.clear()
# print(fruits)  # set()  (빈 세트)

# # Deleting a Set 세트 삭제
# st = {'item1', 'item2', 'item3', 'item4'}
# del st

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# del fruits
# print(fruits)  # NameError: name 'fruits' is not defined

# # Converting List to Set 목록을 집합으로 변환
# lst =  ['item1', 'item2', 'item3', 'item4', 'item1', 'item2']
# st = set(lst)
# print(st)  # {'item1', 'item2', 'item3', 'item4'}

# fruits = ['banana', 'orange', 'mango', 'lemon', 'banana', 'orange']
# fruits_set = set(fruits)
# print(fruits_set)  # {'orange', 'banana', 'mango', 'lemon'}

# # Joining Sets 집합 결합
# st1 = {'item1', 'item2', 'item3', 'item4'}
# st2 = {'item5', 'item6', 'item7', 'item8'}
# st3 = st1.union(st2)
# print(st3)  # {'item1', 'item2', 'item3', 'item4', 'item5', 'item6', 'item7', 'item8'}

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# vegetables = {'tomato', 'potato', 'cabbage', 'onion', 'carrot'}
# print(fruits.union(vegetables))  # {'banana', 'orange', 'mango', 'lemon', 'tomato', 'potato', 'cabbage', 'onion', 'carrot'}

# # update(): st2의 아이템을 전부 st1에 넣어서, st1을 더 크게 만든다
# st1 = {'item1', 'item2', 'item3', 'item4'}
# st2 = {'item5', 'item6', 'item7', 'item8'}
# st1.update(st2)
# print(st1)  # {'item1', 'item2', 'item3', 'item4', 'item5', 'item6', 'item7', 'item8'}

# fruits = {'banana', 'orange', 'mango', 'lemon'}
# vegetables = {'tomato', 'potato', 'cabbage', 'onion', 'carrot'}
# fruits.update(vegetables)
# print(fruits)  # {'banana', 'orange', 'mango', 'lemon', 'tomato', 'potato', 'cabbage', 'onion', 'carrot'}

# # Finding Intersection Items 교차 항목 찾기
# st1 = {'item1', 'item2', 'item3', 'item4'}
# st2 = {'item3', 'item2'}
# st1.intersection(st2)   # {'item3', 'item2'}
# print(st1.intersection(st2))  # {'item3', 'item2'}

# whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
# even_numbers = {0, 2, 4, 6, 8, 10}
# print(whole_numbers.intersection(even_numbers))   # {0, 2, 4, 6, 8}

# python = {'p', 'y', 't', 'h', 'o', 'n'}
# dragon = {'d', 'r', 'a', 'g', 'o', 'n'}
# print(python.intersection(dragon))   # {'o', 'n'}
# intersection()은 결과(새 세트)를 돌려주는 메서드라서 print() 안에 바로 넣을 수 있어요.

# Checking Subset and Super Set 하위 집합 및 수퍼 집합 확인
# ==================================================
# 하위 집합(subset) / 수퍼 집합(superset)
# ==================================================
# 하위 집합 : A의 모든 원소가 B 안에 들어 있으면 → A는 B의 하위 집합 (A ⊂ B)
# 수퍼 집합 : 같은 관계를 반대로 본 것        → B는 A의 수퍼 집합 (B ⊃ A)
#   예) B = {사과, 바나나, 포도, 딸기}
#       A = {사과, 포도}   → A ⊂ B ✅ (전부 B에 있음)
#       C = {사과, 수박}   → C ⊂ B ❌ (수박이 B에 없음, 하나라도 빠지면 아님)
#   비유) 우리 반 ⊂ 우리 학교 / 우리 학교 ⊃ 우리 반
# - 자기 자신도 하위 집합이다 (A ⊂ A ✅)
#
# 파이썬
# A.issubset(B)   → A가 B 안에 쏙 들어가나요?  → True / False (하위 집합)
# B.issuperset(A) → B가 A를 전부 품고 있나요?  → True / False (수퍼 집합)

# Subset: issubset()      (하위집합)
# Super set: issuperset() (수퍼집합)

# st1 = {'item1', 'item2', 'item3', 'item4'} 
# st2 = {'item2', 'item3'}
# print(st2.issubset(st1))  # True
# print(st1.issuperset(st2))  # True

# # whole number = 0을 포함한 자연수
# whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# even_numbers = {0, 2, 4, 6, 8, 10}
# print(whole_numbers.issubset(even_numbers))  # False
# print(whole_numbers.issuperset(even_numbers))  # True
# # ==================================================
# # issubset / issuperset 읽는 법
# # ==================================================
# # 점 앞 = 주인공 → "(점 앞)은 (괄호 안)의 ○○ 집합인가요?"
# #   whole_numbers.issuperset(even_numbers)
# #   → whole_numbers는 even_numbers의 수퍼 집합인가요? (전부 품고 있나요?)

# python = {'p', 'y', 't', 'h', 'o', 'n'}
# dragon = {'d', 'r', 'a', 'g', 'o', 'n'}
# print(python.issubset(dragon))  # False
# print(python.issuperset(dragon))  # False

# # Checking the Difference Between Two Sets 두 세트 간의 차이 확인
# st1 = {'item1', 'item2', 'item3', 'item4'}
# st2 = {'item2', 'item3'}
# print(st2.difference(st1))  # set()  (st2에는 st1에 없는 게 없음)
# print(st1.difference(st2))  # {'item1', 'item4'}  (st1에는 st2에 없는 item1, item4가 있음)

# whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
# even_numbers = {0, 2, 4, 6, 8, 10}
# print(whole_numbers.difference(even_numbers))  # {1, 3, 5, 7, 9}

# python = {'p', 'y', 't', 'h', 'o', 'n'}
# dragon = {'d', 'r', 'a', 'g', 'o', 'n'}
# print(python.difference(dragon))  # {'p', 'y', 't', 'h'}
# print(dragon.difference(python))  # {'d', 'r', 'a'}

# Finding Symmetric Difference Between Two Sets 두 집합 간의 대칭적 차이 찾기
# st1 = {'item1', 'item2', 'item3', 'item4'}
# st2 = {'item2', 'item3'}
# symmetric_difference = 양쪽의 difference를 합친 것
# print(st1.symmetric_difference(st2))  # {'item1', 'item4'}
# st1.symmetric_difference(st2) → st1에만 있는 것 + st2에만 있는 것 = {'item1', 'item4'} (둘 다 있는 item2, item3은 빠짐)
# ==================================================
# symmetric_difference() : 대칭 차집합
# ==================================================
# - 두 세트 중 "한쪽에만" 있는 것 → 둘 다 가진 건 빼고 나머지 전부
#   st1 = {'item1', 'item2', 'item3', 'item4'}
#   st2 = {'item2', 'item3'}
#   st1.symmetric_difference(st2) → {'item1', 'item4'}
#
# difference() vs symmetric_difference()
# - difference()           → 한쪽만 봄   python.difference(dragon) → {'p', 'y', 't', 'h'}
# - symmetric_difference() → 양쪽 다 봄  → {'p', 'y', 't', 'h', 'd', 'r', 'a', 'g'}
#   = 양쪽의 difference를 합친 것 (공통인 'o', 'n'만 빠짐)
#
# union()                → 전부
# intersection()         → 둘 다 가진 것만 (가운데)
# symmetric_difference() → 가운데만 빼고 (양 끝)
#
# - 대칭이라서 점 앞뒤를 바꿔도 결과가 같다 (difference는 다름!)

# st1 = {'item1', 'item2', 'item3', 'item4'}
# st2 = {'item2', 'item3'}
# print(st2.isdisjoint(st1))  # False (st2와 st1은 공통 항목이 있음)

# even_numbers = {0, 2, 4, 6, 8}
# odd_numbers = {1, 3, 5, 7, 9}
# print(even_numbers.isdisjoint(odd_numbers))  # True (even_numbers와 odd_numbers는 공통 항목이 없음)

# python = {'p', 'y', 't', 'h', 'o', 'n'}
# dragon = {'d', 'r', 'a', 'g', 'o', 'n'}
# print(python.isdisjoint(dragon))  # False (python과 dragon은 공통 항목이 있음)

# # Exercises 
# it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
# A = {19, 22, 24, 20, 25, 26}
# B = {19, 22, 20, 25, 26, 24, 28, 27}
# age = [22, 19, 24, 25, 26, 24, 25, 24]
# # Exercises: Level 1
# len(it_companies)  # 7
# it_companies.add('Twitter')  # {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Twitter'}
# it_companies.update(['Samsung', 'LG', 'Naver'])  # {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Twitter', 'Samsung', 'LG', 'Naver'}
# it_companies.remove('Facebook')  # {'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon', 'Twitter', 'Samsung', 'LG', 'Naver'}

# 1-5. remove()와 discard()의 차이
# - 공통점 : 둘 다 세트에서 아이템 하나를 지운다
# - 차이점 : 세트에 "없는 값"을 지우려고 할 때
#   remove('없는 값')  → ❌ KeyError 에러 발생, 프로그램이 멈춘다
#   discard('없는 값') → 에러 없이 조용히 넘어간다 (세트는 그대로)
# - print(세트.discard(...))가 None인 이유 → 에러가 아니라 돌려주는 값(대답)이 없어서
# - 값이 확실히 있으면 remove(), 있는지 모르겠으면 discard()가 안전하다

# Exercises: Level 2
# A.union(B)  # {19, 20, 22, 24, 25, 26, 27, 28}
# A.intersection(B)  # {19, 20, 22, 24, 25, 26}
# A.issubset(B)  # False
# A.union(B)  # {19, 20, 22, 24, 25, 26, 27, 28}
# B.union(A)  # {19, 20, 22, 24, 25, 26, 27, 28}
# B.isdisjoint(A)  # False
# A.symmetric_difference(B)  # {27, 28}
# del A
# del B

# Exercises: Level 3
# age = [22, 19, 24, 25, 26, 24, 25, 24]
# st = set(age)  # {19, 22, 24, 25, 26}
# print(len(age) > len(st))  # True
# 3-2. 문자열, 리스트, 튜플, 세트의 차이
#
#            기호            순서(인덱싱)   수정       중복
# 문자열 str   ' ' 또는 " "    ✅ 있음        ❌ 불가    ✅ 가능
# 리스트 list  [ ]            ✅ 있음        ✅ 가능    ✅ 가능
# 튜플 tuple   ( )  ※쉼표!     ✅ 있음        ❌ 불가    ✅ 가능
# 세트 set     { }  ※빈 건 set() ❌ 없음       ✅ 가능    ❌ 불가 (자동 제거)
#
# - 문자열 : 글자들의 묶음, 바꿀 수 없다 → upper() 등은 새 문자열을 돌려준다
# - 리스트 : 가장 자유로움, 추가/삭제/수정/정렬 다 된다 (append, insert, pop, sort...)
# - 튜플   : 리스트와 비슷하지만 만든 뒤 바꿀 수 없다 → 바꾸려면 list()로 변환
# - 세트   : 순서가 없어서 [0]으로 못 꺼낸다, 중복이 자동으로 사라진다
#            합집합/교집합 등 집합 계산에 쓴다 (union, intersection...)
#
# 수정 불가(immutable) : 문자열, 튜플
# 수정 가능(mutable)   : 리스트, 세트
# split() : 문자열 → 리스트 'I love Python'.split()   # ['I', 'love', 'Python']
# sentence = "I am a teacher and I love to inspire and teach people.".split()
# st = set(sentence)
# print(len(st))  # 10