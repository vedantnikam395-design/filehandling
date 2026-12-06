import shutil as s
import os

def move(filename):
    source = os.getcwd()+ "\\folder1\\" + filename
    dest = os.getcwd()+ "\\folder2\\"
    s.copy(source,dest)
move('txt1.txt')