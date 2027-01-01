# f = open(r'D:\DSA  using java\Ppython\Self_practice\file\demo.txt','w') # opening file in writing mode

# # write data into the file

# f.write("this data is writeen by sandesh using python.")

# f2 = open(r'D:\DSA  using java\Ppython\Self_practice\file\demo.txt','a') # workes as an append mode
#whenver we use a(append) method it will add new text just after the existing one.

# f2.write('This is new line added by apend method')
# f2.close()


# f3 = open(r'D:\DSA  using java\Ppython\Self_practice\file\demo.txt','w')
# f3.write('Something write with write mode. to check if previous data is there or not.')
# f3.close()

f4 = open('random.txt','w')
f4.write('writing on the file which is nor exist.')
f4.close()