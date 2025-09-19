main_str = "Sukanta12 Nath102"
print(f'This is the length of my string {len(main_str)}')
print(main_str[:5]) #Sukan
print(main_str[1:8]) #ukant1
print(main_str[1:12:2]) #u a t 1 a 
# :5 means dont take 5th position strings
# 1:12:2 here the last one means step. Take strings after one gap

print(main_str[5:15:3])
print(main_str[:-9]) # Sukanta1 #last counting --> right to left 9 chars are rejected
print(main_str[-5:-2])
print(main_str[-7:-3])

print(main_str.upper())

print(main_str.lower())

print(main_str.strip())# remove whitespace from beginning or end
print(main_str.replace('12','cdi'))

print(main_str.split(","))

x = "harry"
print(x[-4:-2])

print(main_str.endswith('102'))

print(main_str.endswith('1',3,12)) # searches for 1 in 3 to 12th position

main_str1 = "SukantaNath12"
print(main_str1.isalpha()) #are all alphabet
print(main_str1.isnumeric()) # are all char number
print(main_str1.isalnum()) # A-z,0-9 alphanumeric
   