class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        if x < 10:
            return True
        reverted = 0
        original = x
        while x > 0:
            digit = x % 10
            reverted = reverted * 10 + digit
            x //= 10
        return reverted == original


def test():
    s = Solution()
    assert s.isPalindrome(121) == True
    assert s.isPalindrome(-121) == False
    assert s.isPalindrome(10) == False
    assert s.isPalindrome(12321) == True
    assert s.isPalindrome(12345) == False
    assert s.isPalindrome(0) == True
    assert s.isPalindrome(1001) == True
    assert s.isPalindrome(12345678987654321) == True
    print("выполнено")

if __name__ == "__main__":
    test()
