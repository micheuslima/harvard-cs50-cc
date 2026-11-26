from decimal import Decimal, ROUND_HALF_UP
from math import isfinite

from cs50 import get_float

while True:
    amount = get_float("Change owed: ")
    if isfinite(amount) and amount >= 0:
        break

cents = int((Decimal(str(amount)) * 100).to_integral_value(rounding=ROUND_HALF_UP))
coins = 0
for value in (25, 10, 5, 1):
    count, cents = divmod(cents, value)
    coins += count
print(coins)
