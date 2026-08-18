from fizzbuzz import fizzbuzz

def test_fizzbuzz_with_non_multiple():
    assert fizzbuzz(1)==1
    assert fizzbuzz(2)==2
    assert fizzbuzz(4)==4
    assert fizzbuzz(7)==7

def test_fizzbuzz_with_multiple_of_three():
    assert fizzbuzz(3)=="Fizz"
    assert fizzbuzz(6)=="Fizz"
    assert fizzbuzz(9)=="Fizz"

def test_fizzbuzz_with_multiple_of_five():
    assert fizzbuzz(5)=="Buzz"
    assert fizzbuzz(10)=="Buzz"
    assert fizzbuzz(20)=="Buzz"

def test_fizzbuzz_with_multiple_of_five_and_three():
    assert fizzbuzz(15)=="FizzBuzz"
    assert fizzbuzz(45)=="FizzBuzz"
    assert fizzbuzz(150)=="FizzBuzz"