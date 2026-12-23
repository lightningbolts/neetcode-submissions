class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
    
        for _ in range(32):
            # Calculate carry and apply mask to keep it within 32 bits
            carry = (a & b) & mask
            # Partial sum (XOR) and apply mask
            a = (a ^ b) & mask
            # Shift carry and apply mask
            b = (carry << 1) & mask
            
            if b == 0:
                break
                
        # If the 31st bit (sign bit) is 1, convert to Python's negative representation
        if a > 0x7FFFFFFF:
            return ~(a ^ mask)
            
        return a