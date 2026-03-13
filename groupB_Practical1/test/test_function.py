import pytest
from pytest_pract2 import *

@pytest.mark.parametrize("test_input,expected",[(2,-16.666666666666668),(10.5,-11.944444444444445)])
def test_frahernit(test_input,expected):
    assert fahrenheit_to_celsius(test_input) == expected


@pytest.mark.parametrize("test_input,expected",[("max","xam"),("joe","eoj"),("jaiwin,niwiaj")])
def test_reverse_string(test_input,expected):
    assert reverse_string(test_input) == expected

@pytest.mark.parametrize("a,b,expected",[(2,2,4),(3,3,6)])
def test_reverse_string(a,b,expected):
    assert add(a,b) == expected

@pytest.mark.parametrize("test_input,expected",[("jaiwin,50","jaiwin: 2.2"),("max,80","max: First Class"),("joe,60","joe: 2.1"),("john,40","john: Pass"),("jose,35","jose: Fail")])
def test_classify_student_record(test_input,expected):
    assert classify_student_record(test_input) == expected
    try:
        classify_student_record("joe")
        assert  "Invalid record format"
    except ValueError:
        pass
    try:
        classify_student_record("max,max")
        assert  "Score must be a numbet"
    except ValueError:
        pass
    try:
        classify_student_record("sarah,120")
        assert  "Score out of range"
    except ValueError:
        pass
    try:
        classify_student_record("siya,-1")
        assert  "Score out of range"
    except ValueError:
       pass



@pytest.fixture
def result():
    return load_results("results.txt")


@pytest.mark.parametrize("test_input,expected",[("team1",17),("team2",34),("team3",68),("team4",8),("team5",25)])
def test_calculate_team_points(result,test_input,expected):
    assert calculate_team_points(result,test_input) == expected