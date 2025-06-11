 # format specifiers = {value:flags} format a value based on what flags are inserted

# :.(number)f = round to that many decimal places (fixed point)
num_1 = 3000000.1427689
print(f"{num_1:.2f}")
# :(number) = allocate that many spaces
print(f"{num_1:100}")
# :0(number) = allocate and zero pad that many spaces
print(f"{num_1:0100}")
# :< = Left justify
print(f"{num_1:<100}")
# :> = Right justify
print(f"{num_1:>100}")
# :^ = center align
print(f"{num_1:^100}")
# :+ = use a plus sign to indicate positive values
print(f"{num_1:+}")
# := = place sign to leftmost position
print(f"{num_1:=100}")
# :  = insert space before positive numbers
print(f"{num_1: }")
# :, = comma separator
print(f"{num_1:,}")