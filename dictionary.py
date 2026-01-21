my_dic = {}
my_dic = {1: 'apple', 2: 'banana', 3: 'cherry'}
my_dic = {'name': 'Akshaj', 'age': 20, }
my_dic = {'name': 'Anvehsa', 1: [ 2, 3, 4]}
print(my_dic)
print(my_dic['name'])
my_dic['age'] = 21
print(my_dic)
my_dic['address'] = 'New York'
print(my_dic)
my_dic.pop('age')
print(my_dic)
print("Address:", my_dic.get('address'))
my_dic.clear()
print(my_dic)