#current working directory
import os
os.getcwd()

#absolute path -> gives from the bigining of the path
f = open(r'D:\DSA  using java\Ppython\Self_practice\file\intro.txt')

# relative path

# f1 = open(r'Self_practice\file\intro.txt')

# text= f.read()

text = f.readlines()
f.close()
print(text)