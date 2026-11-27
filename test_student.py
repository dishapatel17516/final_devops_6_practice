from student import student_d

def test_student():
    result = student_d("Disha", "123", "KLE", "Hubli" , "disha@123")

    assert result == ("Disha", "123", "KLE", "Hubli" , "disha@123")