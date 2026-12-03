s = input()
s_digit = 0
s_alpha = 0 
s_cl = 0
for x in s:
	if x.isdigit():
		s_digit += 1
	elif x.isalpha():
		s_alpha += 1
	else:
		s_cl += 1
print(s_alpha , s_digit , s_cl)