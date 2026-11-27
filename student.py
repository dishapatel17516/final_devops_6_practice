import sys

def student_d(name , USN , collage , city , email):
    return name , USN , collage , city , email

if __name__ == "__main__":
    name = sys.argv[1]
    USN = sys.argv[2]
    collage = sys.argv[3]
    city = sys.argv[4]
    email = sys.argv[5]
    print("student name: ", name)
    print(" USN: ",USN)
    print(" your collage: ",collage)
    print(" city: ", city)
    print("email :", email)