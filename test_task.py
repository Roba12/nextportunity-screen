import pytest
from solution import reverse_string, fizzbuzz, sum_array

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"

def test_fizzbuzz():
    assert fizzbuzz(15) == [1,2,"Fizz",4,"Buzz","Fizz",7,8,"Fizz","Buzz",11,"Fizz",13,14,"FizzBuzz"]
    assert fizzbuzz(3) == [1,2,"Fizz"]
    assert fizzbuzz(5) == [1,2,"Fizz",4,"Buzz"]

def test_sum_array():
    assert sum_array([1,2,3,4,5]) == 15
    assert sum_array([]) == 0
    assert sum_array([-1,0,1]) == 0
    assert sum_array([10]) == 10

def calculate_score():
    """Calculate test score based on passing tests"""
    import sys
    try:
        # Run pytest programmatically
        result = pytest.main(["--tb=short", "-q"])
        
        # Map pytest exit codes to scores
        # 0 = all passed, 1 = some failed, >1 = error
        if result == 0:
            score = 100
            print(f"\n🎉 All tests passed! Score: {score}/100")
        elif result == 1:
            # Partial credit - count passed tests
            import subprocess
            output = subprocess.run(
                [sys.executable, "-m", "pytest", "--tb=no", "-q"],
                capture_output=True,
                text=True
            )
            lines = [l for l in output.stdout.split('\n') if l.startswith('test_')]
            passed = sum(1 for l in lines if 'PASSED' in l or 'passed' in l)
            total = len(lines)
            score = int((passed / total) * 100) if total > 0 else 0
            print(f"\n📊 Tests passed: {passed}/{total}. Score: {score}/100")
        else:
            score = 0
            print(f"\n❌ Test execution failed. Score: {score}/100")
        
        return score
    except Exception as e:
        print(f"\n⚠️ Error calculating score: {e}")
        return 0

if __name__ == "__main__":
    calculate_score()