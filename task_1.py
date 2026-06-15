


# if else & For loop statement




















# -----------------------------------------------------------------
# Data structure:


# Dictionary  ==> Get,Pop,Clear,delete


# User_dic = {'User_name': 'Groot','operation':'earth1','port':123

# }

# del User_dic
# User_dic.pop('port')
# User_dic.clear()

# print(User_dic)
# print(User_dic.get('User_name'))
# print(User_dic.pop('port'))


# Tuple immutable

# my_tuple = ('david','jones','jack',5,4)
# # print(len(my_tuple))
# my_tuple[1] = 'daddy'   => Error
# print(my_tuple)

# update

# my_set = {'david','jones','jack',5,4}
# my_set.update (['black perl',7])
# print(my_set)

# add

# my_set = {'david','jones','jack',5,4}
# my_set.add ('black perl')
# print(my_set)



# clear

# my_set = {'david','jones','jack',5,4}
# my_set.clear ()
# print(my_set)


# discard

# my_set = {1,2,3,4,5,6,7,7,5,4}
# my_set.discard (4)
# print(my_set)


# (SET & TUPLES) it won't take 0-n index ==>  Discard,clear,add,update
#  no more dublicates
# my_set = {1,2,3,4,5,6,7,7,5,4}
# print(my_set)
# print(len(my_set))

# for i in my_set:
#     print(i)






# ------------------------------------------------------------------------

# Sort
# My_string = ['thor','groot','captain','ironman']
# My_string.sort()
# print(My_string)

# pop (index value for applicable)

# My_string = ['thor','groot','captain','ironman']
# My_string.pop(3)
# print(My_string)


#remove
# My_list = [40,50,60,70]
# My_list.remove(60)
# print(My_list)


#insert ( index based one)

# My_string = ['thor','groot','captain','ironman']
# My_string.insert(1,'squill')
# print(My_string)

# Append

# My_list = [40,50,60,70]
# My_list.append(1000)
# print(My_list)


# sclicing

# My_string = ['thor','groot','captain','ironman']
# print(My_string [0:2])

# ----------------------------------------------------

# User Input (LIST)  => Slicing, append,insert,remove,pop, sort

# My_list = [40,50,60,70]
# My_string = ['thor','groot','captain','ironman']
# My_list[0] = 7
# My_string[1] = 'bucky'
# print(len(My_list))
# print(My_string)
# print(My_list)







# -----------------------------------------------------------------

#string:


# sentence = 'Hello {}'
# sentence1 = '{} what special today, for you?'
# first_name = 'Sindhu'
# last_name = 'Bharathi'

# print(sentence.format(first_name))
# print(f' Hi {first_name}')
# print(f'Hi {first_name} {last_name} your name to pretty')
# print(sentence1.format(first_name,last_name))
















# (variable)
# lost = 10
# print(lost)


# Assignment:
# you have 50$, you buy item that is 15 with a tax of 3% print how much money you have left


# money = 50
# item = 15
# tax = 0.3

# money_left = money - item - (item*tax)
# print(money_left)
# print(50 -15-(15*0.3))









# ----------------------------------------------------------



# method overriding

# class animal():
#     def type_of(self):
#         print('wild animal')

# class lion(animal):
#     def type_of(self):
#         print('grrru')

# p1 = animal()
# p1.type_of()









# --------------------------------------------------
# polimorpism

# class payment():
#     def pay(self):
#         pass

# class g_pay():
#     def pay(self):
#         print('google payment recevied')

# class paytm():
#     def pay(self):
#         print('ptm amount recevied')

# class handcash():
#     def pay(self):
#         print('raw cash handled')
# amount = [g_pay(),paytm(),handcash()]
# for c in amount:
#     c.pay()
    








# class pdf_file():
#     def generate(self):
#         print('Elborate the pdf file concept')

# class csv_file():
#     def generate(self):
#         print('elborate the csv file concept')

# report = [pdf_file(),csv_file()]
# for r in report:
#     r.generate()



# ----------------------------------------------------------------------

# multilevel inhertance:

# class gail():
#     def wardman(self):
#         print('the full control by wardmaan')

# class first_levelprsn(gail):
#     def below18(self):
#         print('they are attending schl bases')

# class second_levelprsn(first_levelprsn):
#     def above18(self):
#         print('real acquest on the jail')

# p1 = second_levelprsn()
# p1.wardman()
# p1.below18()
# p1.above18()






# ---------------------------------------------------------------------


# Inhertance :

# class faritale():
#     def prince(self):
#         print('he is a king')

# class kingdom(faritale):
#     pass

# R1 = kingdom()
# R1.prince()



# class user():
#     def trail1(self):
#         print('currently trail1 one is start')

# class clinicalprg(user):
#     def trail2(self):
#         print('trail2 have been start now')

# c1 = clinicalprg()
# c1.trail1()
# c1.trail2()

    
# ---------------------------------------------------------------------

# class school:
#     def __init__(self, name ,section):
#         self.name = name
#         self.section = section

#     def display(self):
#         print(self.name,self.section)

# p1 = school( 'siva', 'A')
# p1.display()


# class familycard:
#     def __init__(self, father , age):
#         self.father = father
#         self.age = age

#     def eligibility(self):
#         if self.age > 18:
#             print('under eligbility')
#         else:
#             print('under non-eligbility')
# p1 = familycard('Ramu',50)
# p1.eligibility()




# OOPS CONCEPT