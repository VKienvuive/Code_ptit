s = input().lower().split()
email = ""
for i in range(len(s)):
    if i == len(s) - 1:
        email += s[i] + "@ptit.edu.vn"
    else:
        email += s[i][0]
print(email)