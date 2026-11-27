import sys

def student_d(name , USN , collage , city):
    return name , USN , collage , city

if __name__ == "__main__":
    name = int(input(sys.argv[1]))
    USN = int(input(sys.argv[2]))
    collage = int(input(sys.argv[3]))
    city = int(input(sys.argv[4]))
    print("student name: ", name)
    print(" USN: ",USN)
    print(" your collage: ",collage)
    print(" city: ", city)
