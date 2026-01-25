def compress(decom):
    length = len(decom)
    com = ""
    i = 0
    if decom == "":
        return ""
    if length == 1:
        return decom
    while True:
        j = i+1
        if length >= 2:
            while decom[i] == decom[j]:
                if j == length - 1:
                    com += decom[i]
                    com += str(j-i)
                    return com
                j += 1
            if decom[i] != decom[j]:
                num = j-i
                com += decom[i]
                if num != 1:
                    com += str(num)
                i = j


def decompress(com):
    length = len(com)
    decom = ""
    if com == "":
        return ""
    elif length == 1:
        return com
    else:
        for i in range(length):
            if i != length - 1:
                if com[i].isalpha() & com[i+1].isdigit():
                    decom += com[i]*int(com[i+1])
                elif com[i].isalpha() & com[i+1].isalpha():
                    decom += com[i]
                elif com[i].isdigit():
                    pass
                elif com[i] == length - 1:
                    decom += com[i]
            else:
                if com[i].isalpha():
                    decom += com[i]
        return decom




print((decompress("a3b2cd4e8f2g")))
print(compress("aaabcccddddeffffggggggg"))