from student import student_d

def test_student():
    result = student_d("Disha", "123", "KLE", "Hubli")

    assert result == ("Disha", "123", "KLE", "Hubli")