"""Translate binomial-basis coefficients by an integer using Vandermonde's identity."""
from functools import lru_cache
import os
import subprocess

@lru_cache(maxsize=4)
def choices(base):
    row = [1]
    for j in range(1,base+1):
        row.append(row[-1]*(base-j+1)//j)
    return row

def translate(row,base):
    # Reverse the input to express sum_j c_j binom(base,j-i) as a convolution.
    # Offset the signed input; each digit of the product is then nonnegative.
    offset = max(0,-min(row))
    largest = max(row)+offset
    width = max(1,(largest.bit_length()+base+7)//8)
    kernel = choices(base)
    left = b''.join((c+offset).to_bytes(width,'little') for c in reversed(row))
    right = b''.join(c.to_bytes(width,'little') for c in kernel)
    accelerator = os.environ.get('GST_PACKED_MUL')
    if accelerator:
        header = f'{len(left)} {len(right)}\n'.encode('ascii')
        product = subprocess.check_output([accelerator],input=header+left+right)
    else:
        integer = int.from_bytes(left,'little')*int.from_bytes(right,'little')
        product = integer.to_bytes((integer.bit_length()+7)//8,'little')
    result = []
    correction = 0
    for i in range(len(row)):
        if i<len(kernel):
            correction += offset*kernel[i]
        digit = int.from_bytes(product[i*width:(i+1)*width],'little')
        result.append(digit-correction)
    return result[::-1]
