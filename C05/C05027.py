n = int(input())
min_a , min_b = 10e7, 10e7
for x in range(n):
	a , b = map(int,input().split())
	if a < min_a : min_a = a
	if b < min_b : min_b = b
print(min_a * min_b)